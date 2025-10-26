#!/usr/bin/env python3
"""
download_disgenet_v4.py
下载公开的 DisGeNET Gene–Disease Associations (GDA) 数据集
"""
import requests
from pathlib import Path

# ✅ 新的 Zenodo 公开地址（DisGeNET RDF 资源，包含全部 GDA）
url = "https://zenodo.org/records/10681325/files/all_gene_disease_associations.tsv.gz?download=1"
out = Path(r"C:\Users\Yan Kang\son_wes_out\annot\disgenet.tsv.gz")

print(f"📦 正在下载公开版 DisGeNET 数据： {url}")

r = requests.get(url, stream=True)
if r.status_code != 200:
    raise SystemExit(f"❌ 下载失败: HTTP {r.status_code}")
with open(out, "wb") as f:
    for chunk in r.iter_content(chunk_size=8192):
        f.write(chunk)

print(f"✅ 下载完成：{out} ({out.stat().st_size / 1024:.1f} KB)")
