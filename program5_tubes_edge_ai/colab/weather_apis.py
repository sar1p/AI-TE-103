"""
Unified 3-API Free No-Key Weather Client for Dayeuhkolot / Telkom University.
- BMKG Publik:  https://api.bmkg.go.id/publik/prakiraan-cuaca?adm4=32.04.12.2002
- Open-Meteo:   https://api.open-meteo.com/v1/forecast (lat=-6.9733, lon=107.6303)
- MET Norway:   https://api.met.no/weatherapi/locationforecast/2.0/compact (lat=-6.9733, lon=107.6303)

Always attributes BMKG data with "Sumber: BMKG".
Normalizes every available API into:
  - rain_risk in [0.0, 1.0]
  - cloud_norm in [0.0, 1.0]
  - temp_c (float, deg C)
  - rh_pct (float, %)
Consensus averages whichever APIs succeed (api_ok_count in 0..3).
"""

from __future__ import annotations

import json
import math
import os
import time
from typing import Any

import requests

LATITUDE = -6.9733
LONGITUDE = 107.6303
BMKG_ADM4 = "32.04.12.2002"
USER_AGENT = "DryGuard-EdgeAI-TelkomU/1.0 (github.com/sar1p/AI-TE-103)"

BMKG_URL = f"https://api.bmkg.go.id/publik/prakiraan-cuaca?adm4={BMKG_ADM4}"
OPEN_METEO_URL = (
    "https://api.open-meteo.com/v1/forecast?"
    f"latitude={LATITUDE}&longitude={LONGITUDE}"
    "&current=temperature_2m,relative_humidity_2m,rain,cloud_cover"
    "&hourly=precipitation_probability,rain,cloud_cover"
    "&forecast_hours=3&timezone=Asia%2FJakarta"
)
MET_NO_URL = (
    "https://api.met.no/weatherapi/locationforecast/2.0/compact?"
    f"lat={LATITUDE}&lon={LONGITUDE}"
)


def _clamp01(x: float) -> float:
    return max(0.0, min(1.0, float(x)))


def map_bmkg_rain_risk(weather_code: int | None, weather_desc: str = "") -> float:
    """
    Verified live BMKG Publik API v2 weather codes:
      0..2  = Cerah / Cerah Berawan -> 0.05
      3..4  = Berawan / Berawan Tebal -> 0.20
      5/10/45 = Udara Kabur / Asap / Kabut -> 0.25
      60/61 = Hujan Ringan -> 0.65 (verified: 61 = 'Hujan Ringan' live!)
      63    = Hujan Sedang -> 0.85
      65/80/95/97 = Hujan Lebat / Hujan Petir -> 1.00
    Includes case-insensitive weather_desc substring fallback.
    """
    if weather_code is not None:
        if weather_code in (65, 80, 95, 97):
            return 1.0
        if weather_code == 63:
            return 0.85
        if weather_code in (60, 61):
            return 0.65
        if weather_code in (5, 10, 45):
            return 0.25
        if weather_code in (3, 4):
            return 0.20
        if weather_code in (0, 1, 2):
            return 0.05

    desc = (weather_desc or "").lower()
    if "petir" in desc or "lebat" in desc:
        return 1.0
    if "sedang" in desc and "hujan" in desc:
        return 0.85
    if "hujan" in desc or "gerimis" in desc:
        return 0.65
    if "kabut" in desc or "kabur" in desc:
        return 0.25
    if "berawan" in desc:
        return 0.20
    return 0.05


def map_met_symbol_rain_risk(symbol_code: str) -> float:
    s = (symbol_code or "").lower()
    if "heavyrain" in s or "thunder" in s:
        return 1.0
    if "rainshowers" in s or ("rain" in s and "light" not in s):
        return 0.80
    if "lightrain" in s or "drizzle" in s or "sleet" in s:
        return 0.60
    if "fog" in s:
        return 0.25
    if "cloudy" in s and "partly" not in s:
        return 0.20
    return 0.05


def fetch_bmkg(timeout: int = 10) -> dict[str, Any]:
    t0 = time.perf_counter()
    try:
        resp = requests.get(
            BMKG_URL,
            headers={"User-Agent": USER_AGENT, "Accept-Encoding": "identity"},
            timeout=timeout,
        )
        resp.raise_for_status()
        raw_text = resp.text
        data = resp.json()
        # Flatten first 2 forecast slots from data[0].cuaca
        slots: list[dict[str, Any]] = []
        for group in data.get("data", [{}])[0].get("cuaca", []):
            if isinstance(group, list):
                for item in group:
                    slots.append(item)
                    if len(slots) >= 2:
                        break
            if len(slots) >= 2:
                break
        if not slots:
            raise ValueError("BMKG returned empty cuaca slots")

        s0 = slots[0]
        s1 = slots[1] if len(slots) > 1 else s0
        r0 = map_bmkg_rain_risk(s0.get("weather"), str(s0.get("weather_desc", "")))
        r1 = map_bmkg_rain_risk(s1.get("weather"), str(s1.get("weather_desc", "")))
        # Take near-term max risk across current + next 3h slot
        rain_risk = _clamp01(max(r0, r1))
        tcc0 = float(s0.get("tcc", 0.0))
        tcc1 = float(s1.get("tcc", tcc0))
        cloud_norm = _clamp01(((tcc0 + tcc1) / 2.0) / 100.0)
        return {
            "source": "BMKG",
            "attribution": "Sumber: BMKG",
            "ok": True,
            "latency_ms": round((time.perf_counter() - t0) * 1000.0, 1),
            "bytes": len(raw_text.encode("utf-8")),
            "rain_risk": round(rain_risk, 4),
            "cloud_norm": round(cloud_norm, 4),
            "temp_c": float(s0.get("t", 0.0)),
            "rh_pct": float(s0.get("hu", 0.0)),
            "weather_code": int(s0.get("weather", 0)),
            "weather_desc": str(s0.get("weather_desc", "")),
            "slot_time": str(s0.get("local_datetime", "")),
            "raw_sample": raw_text[:2800],
        }
    except Exception as exc:
        return {
            "source": "BMKG",
            "attribution": "Sumber: BMKG",
            "ok": False,
            "error": str(exc),
            "latency_ms": round((time.perf_counter() - t0) * 1000.0, 1),
        }


def fetch_open_meteo(timeout: int = 10) -> dict[str, Any]:
    t0 = time.perf_counter()
    try:
        resp = requests.get(
            OPEN_METEO_URL,
            headers={"User-Agent": USER_AGENT, "Accept-Encoding": "identity"},
            timeout=timeout,
        )
        resp.raise_for_status()
        raw_text = resp.text
        data = resp.json()
        cur = data.get("current", {})
        hr = data.get("hourly", {})
        pp = [float(x or 0.0) for x in hr.get("precipitation_probability", [])[:3]]
        rain = [float(x or 0.0) for x in hr.get("rain", [])[:3]]
        cc = [float(x or 0.0) for x in hr.get("cloud_cover", [])[:3]]

        pp_next = max(pp[1:3]) if len(pp) >= 2 else (pp[0] if pp else 0.0)
        rain_next = max(rain[1:3]) if len(rain) >= 2 else (rain[0] if rain else 0.0)
        rain_from_mm = 1.0 - math.exp(-rain_next / 1.5)
        rain_risk = _clamp01(max(pp_next / 100.0, rain_from_mm))
        cloud_vals = cc[:2] if len(cc) >= 2 else cc
        cloud_norm = _clamp01((sum(cloud_vals) / len(cloud_vals) / 100.0) if cloud_vals else 0.0)
        return {
            "source": "Open-Meteo",
            "ok": True,
            "latency_ms": round((time.perf_counter() - t0) * 1000.0, 1),
            "bytes": len(raw_text.encode("utf-8")),
            "rain_risk": round(rain_risk, 4),
            "cloud_norm": round(cloud_norm, 4),
            "temp_c": float(cur.get("temperature_2m", 0.0)),
            "rh_pct": float(cur.get("relative_humidity_2m", 0.0)),
            "pp_next_2h": round(pp_next, 1),
            "rain_next_2h_mm": round(rain_next, 2),
            "slot_time": str(cur.get("time", "")),
            "raw_sample": raw_text,
        }
    except Exception as exc:
        return {
            "source": "Open-Meteo",
            "ok": False,
            "error": str(exc),
            "latency_ms": round((time.perf_counter() - t0) * 1000.0, 1),
        }


def fetch_met_no(timeout: int = 10) -> dict[str, Any]:
    t0 = time.perf_counter()
    try:
        resp = requests.get(
            MET_NO_URL,
            headers={"User-Agent": USER_AGENT, "Accept-Encoding": "identity"},
            timeout=timeout,
        )
        resp.raise_for_status()
        raw_text = resp.text
        data = resp.json()
        ts = data.get("properties", {}).get("timeseries", [])
        if not ts:
            raise ValueError("MET Norway returned empty timeseries")
        entry = ts[0]
        inst = entry.get("data", {}).get("instant", {}).get("details", {})
        n1 = entry.get("data", {}).get("next_1_hours", {})
        n6 = entry.get("data", {}).get("next_6_hours", {})
        p1 = float(n1.get("details", {}).get("precipitation_amount", 0.0))
        p6 = float(n6.get("details", {}).get("precipitation_amount", 0.0))
        sym = str(n1.get("summary", {}).get("symbol_code", ""))
        rain_risk = _clamp01(
            max(
                1.0 - math.exp(-p1 / 1.0),
                0.7 * (1.0 - math.exp(-p6 / 3.0)),
                map_met_symbol_rain_risk(sym),
            )
        )
        cloud_norm = _clamp01(float(inst.get("cloud_area_fraction", 0.0)) / 100.0)
        return {
            "source": "MET Norway",
            "ok": True,
            "latency_ms": round((time.perf_counter() - t0) * 1000.0, 1),
            "bytes": len(raw_text.encode("utf-8")),
            "rain_risk": round(rain_risk, 4),
            "cloud_norm": round(cloud_norm, 4),
            "temp_c": float(inst.get("air_temperature", 0.0)),
            "rh_pct": float(inst.get("relative_humidity", 0.0)),
            "precip_1h_mm": round(p1, 2),
            "precip_6h_mm": round(p6, 2),
            "symbol_code": sym,
            "slot_time": str(entry.get("time", "")),
            "expires": resp.headers.get("Expires", ""),
            "raw_sample": raw_text[:2400],
        }
    except Exception as exc:
        return {
            "source": "MET Norway",
            "ok": False,
            "error": str(exc),
            "latency_ms": round((time.perf_counter() - t0) * 1000.0, 1),
        }


def fetch_all_weather_consensus(timeout: int = 10) -> dict[str, Any]:
    results = [
        fetch_bmkg(timeout=timeout),
        fetch_open_meteo(timeout=timeout),
        fetch_met_no(timeout=timeout),
    ]
    ok_list = [r for r in results if r.get("ok")]
    if ok_list:
        rain_risk = round(sum(r["rain_risk"] for r in ok_list) / len(ok_list), 4)
        cloud_norm = round(sum(r["cloud_norm"] for r in ok_list) / len(ok_list), 4)
        temp_c = round(sum(r["temp_c"] for r in ok_list) / len(ok_list), 2)
        rh_pct = round(sum(r["rh_pct"] for r in ok_list) / len(ok_list), 1)
    else:
        rain_risk = cloud_norm = temp_c = rh_pct = 0.0

    # Strip raw_sample from top-level summary display while keeping accessible via raw_payloads
    compact = []
    for r in results:
        c = {k: v for k, v in r.items() if k != "raw_sample"}
        compact.append(c)

    return {
        "location": {
            "name": "Dayeuhkolot / Telkom University, Kab. Bandung",
            "lat": LATITUDE,
            "lon": LONGITUDE,
            "adm4": BMKG_ADM4,
        },
        "attribution": "Sumber: BMKG, Open-Meteo, MET Norway",
        "api_ok_count": len(ok_list),
        "rain_risk": rain_risk,
        "cloud_norm": cloud_norm,
        "temp_c": temp_c,
        "rh_pct": rh_pct,
        "apis": compact,
        "_raw_samples": {r["source"]: r.get("raw_sample", "") for r in results if r.get("ok")},
    }


def save_parser_fixtures(out_dir: str) -> None:
    os.makedirs(out_dir, exist_ok=True)
    res = fetch_all_weather_consensus()
    samples = res.pop("_raw_samples", {})
    name_map = {
        "BMKG": "fixture_bmkg_chunk.json",
        "Open-Meteo": "fixture_open_meteo.json",
        "MET Norway": "fixture_met_no_chunk.json",
    }
    for src, fname in name_map.items():
        if src in samples and samples[src]:
            with open(os.path.join(out_dir, fname), "w", encoding="utf-8") as f:
                f.write(samples[src])
    with open(os.path.join(out_dir, "fixture_summary.json"), "w", encoding="utf-8") as f:
        json.dump(res, f, indent=2)


if __name__ == "__main__":
    data = fetch_all_weather_consensus()
    samples = data.pop("_raw_samples", {})
    print(json.dumps(data, indent=2, ensure_ascii=False))
    print(f"Raw sample lengths: { {k: len(v) for k, v in samples.items()} }")
