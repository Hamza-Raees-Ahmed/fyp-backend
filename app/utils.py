def calculate_solar(system_kw: float, panel_watt: int):

    sun_hours = 5.5
    efficiency = 0.8

    panel_count = int((system_kw * 1000) / panel_watt)

    actual_kw = (panel_count * panel_watt) / 1000

    daily_kwh = actual_kw * sun_hours * efficiency
    monthly_kwh = daily_kwh * 30

    return {
        "panel_count": panel_count,
        "system_kw": round(actual_kw, 2),
        "daily_kwh": round(daily_kwh, 2),
        "monthly_kwh": round(monthly_kwh, 2)
    }