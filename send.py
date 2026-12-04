import os
import requests

token = os.environ["TELEGRAM_TOKEN"]
chat_id = os.environ["CHANNEL_ID"]

# (rilis, bulan data, previous, forecast, actual) dalam ribuan pekerjaan
data = [
    ("11 Feb", "Jan", 48, 70, 130),
    ("06 Mar", "Feb", 126, 59, -92),
    ("03 Apr", "Mar", -133, 60, 178),
    ("08 Mei", "Apr", 185, 62, 115),
    ("05 Jun", "Mei", 179, 85, 172),
    ("02 Jul", "Jun", 129, 110, 57),
    ("07 Agu", "Jul", 20, 80, -23),
    ("04 Sep", "Agu", 23, 56, 162),
    ("02 Okt", "Sep", 133, 90, 29),
    ("06 Nov", "Okt", 60, 65, 165),
    ("04 Des", "Nov", 144, 90, -6),
]

baris = [f"{'Rilis':6}  {'Bln':3}  {'Prev':>5} {'Fcst':>5} {'Act':>5} {'Selisih':>7}"]
for rilis, bulan, prev, fcst, act in data:
    selisih = act - fcst
    baris.append(f"{rilis:6}  {bulan:3}  {prev:5d} {fcst:5d} {act:5d} {selisih:+7d}")

teks = (
    "<b>US NFP 2026 (ribuan pekerjaan)</b>\n"
    "<pre>" + "\n".join(baris) + "</pre>\n"
    "Selisih = Actual - Forecast.\n"
    "Sumber: Trading Economics (konsensus). "
    "Previous = angka revisi saat rilis.\n"
    "Bukan saran trading."
)

r = requests.post(
    f"https://api.telegram.org/bot{token}/sendMessage",
    data={"chat_id": chat_id, "text": teks, "parse_mode": "HTML"},
)
print(r.status_code, r.text)
