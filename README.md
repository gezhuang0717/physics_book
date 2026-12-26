# University Physics & Physics Laboratory · 大学物理与大学物理实验

**v0.1.0** · Source collection / 资料归档 · 2026-12-27T00:51:40+02:00 Helsinki · 2026-12-26T22:51:40+00:00 UTC  
[Predecessor / 前版](https://github.com/gezhuang0717/physics_book/commit/5ea22c46b9a9c8c1012366670876144fff2afc80)

[Browse all 78 resources · 浏览全部资源](sources/README.md) | [Original CSV · 原始清单](RESOURCE_INDEX.csv) | [Commit lock · 版本锁定表](sources/lock.csv) | [Checksums · 校验清单](SHA256SUMS.txt)

## Get the books and code · 获取教材与代码

45 Git submodules point to exact upstream revisions. 33 other entries are references only. The parent ZIP excludes submodule contents. For a smaller download, the first update below retrieves only OSTP and General Physics Lab. The second retrieves all 45. Use Git and Python 3.

45 项通过 Git 子模块固定版本，另 33 项只保留链接。主仓库 ZIP 不含子模块内容。第一条 update 只取两项重点资源，第二条取全部 45 项。脚本只检查索引、校验值和版本，不运行第三方代码。

```sh
git clone https://github.com/gezhuang0717/physics_book.git
cd physics_book
python3 verify.py
git submodule update --init -- sources/01-OSTP--PhysicsArtofModelling sources/24-yuxuan6426--general-physics-lab
git submodule update --init --jobs 4
python3 verify.py --checkout
```

## Editorial handoff · 编辑交接

- **University Physics / 大学物理** — [OSTP figures](https://github.com/OSTP/PhysicsArtofModelling/tree/0f855aea4ab07beafe56413fe9f35c1f37c4c469/tex/figures) by Ryan D. Martin, Emma Neary, Joshua Rinaldo and Olivia Woodman et al. [README](https://github.com/OSTP/PhysicsArtofModelling/blob/0f855aea4ab07beafe56413fe9f35c1f37c4c469/README.md) lists BY-SA 4.0 and a NASA exception. [Preface](https://github.com/OSTP/PhysicsArtofModelling/blob/0f855aea4ab07beafe56413fe9f35c1f37c4c469/tex/Preface.tex) lists BY-SA 3.0. Resolve the version and individual credits before reuse. 插图许可版本冲突，逐图核对并排除另署名素材。
- **Laboratory / 大学物理实验** — [缪雨轩 · General Physics Lab](https://github.com/yuxuan6426/general-physics-lab/blob/1c60945685c18eeb55ee2db9024dacbb8125ed4a/LICENSING.md) separates MIT code from CC BY 4.0 original writing and curated data. [Third-party notices](https://github.com/yuxuan6426/general-physics-lab/blob/1c60945685c18eeb55ee2db9024dacbb8125ed4a/THIRD_PARTY_NOTICES.md) cover other material. Keep IDs 24 and 25 separate. 两个版本分别保留。逐实验核实原始读数、推算值和示例来源后再分析。此版未验证实测数据或此前计算。
- **Review / 复核** — ID 43 has conflicting CC0 and BY-SA notices. ID 71 has CC0 alt text with a BY-SA link. ID 26 is noncommercial. 43、71 的标注不一致，26 限非商业。IDs 63, 64, 69 and 71 moved. 原始链接及新地址见版本表。
- **Scope / 范围** — Root filenames and README statements guide discovery. The 2026-12-25 CSV is historical, including its reuse claims. No blanket licence or scientific validation is implied. 原表中的借用记录不表示本版已采用。两套教材正文、图件与实验分析尚未纳入此版。Record source SHA, file, author, licence, modifications and data provenance for each future adaptation. 后续改编逐项记录版本、路径、署名、许可、改动及数据来源。
