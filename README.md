# Harvey Lab VC Bench

43 个创业公司与风险投资任务的完整测评归档，比较 DeepSeek 4.1 Flash 与 Claude Haiku 5.5，统一由 Gemini 4 Hydrogen 评分。

测评批次：`vc43-flash-haiku-gemini-20261203`。运行完成于 2026-12-04；2026-12-07 补充 HTML 中的原始评分 prompt、交付文件链接及独立归档，未重新运行模型或改变评分结果。

## 查看报告

下载或 clone 整个仓库后，用浏览器打开根目录的 [index.html](index.html)，即可进入 [43 题比较报告](results/batches/vc43-flash-haiku-gemini-20261203/comparison.html)。也可以在仓库根目录运行：

```sh
python3 -m http.server 8765 --bind 127.0.0.1
```

然后打开 <http://127.0.0.1:8765/>。HTML 不依赖外部服务，文件链接使用相对路径。GitHub 的文件页面显示 HTML 源码，浏览完整交互报告请使用本地浏览器。

报告中，每个任务都可以展开全部 criteria 的原始 `match_criteria` 评分 prompt；点击模型得分可查看每一项的 prompt、判分理由与交付文件。通用 Judge prompt 模板、原始任务说明和 JSON 数据均可回查。模板中的任务标题与 output 文本占位符在实际评分时由评测框架填入，页面不将模板误标为完整的逐次 API 请求。

## 覆盖范围

| 项目 | 数量 |
| --- | ---: |
| 测试任务 | 43 |
| 最终模型运行 | 86 |
| 每模型评分项 | 2,576 |
| 评分记录总数 | 5,152 |
| Output 文件（含 memo 及其他交付产物） | 161 |
| 裁判评分错误 | 0 |

DeepSeek 有 5 次最终运行没有生成 output 文件，页面和 [provenance.json](provenance.json) 均明确标注；归档中没有为这些运行补造 memo。

| 指标 | DeepSeek 4.1 Flash | Claude Haiku 5.5 |
| --- | ---: | ---: |
| 全项通过任务 | 0 / 43 | 1 / 43 |
| 逐题平均评分项通过率 | 75.02% | 89.38% |
| 合并评分项通过率 | 1,974 / 2,576（76.63%） | 2,320 / 2,576（90.06%） |

任务胜负：DeepSeek 7，Haiku 33，持平 3。以上只是本类别、本次运行和该裁判下的结果。主机休眠影响了记录的耗时，不能据此比较模型速度。缺失交付文件的评分项由框架直接判 fail，其余由 Gemini 评分。重试只用于基础设施中断，保留已完成结果；详情见批次 manifest 和重试记录。

## 文件结构

- `tasks/emerging-companies-venture-capital/`：43 个原始任务、全部 criteria、输入文档。
- `results/emerging-companies-venture-capital/`：86 次最终运行的 output、scores、metrics、config、transcript、HTML，以及保留下来的工作文件。
- `results/batches/vc43-flash-haiku-gemini-20261203/`：总览 HTML/JSON、配置与输入指纹、4,871 条裁判 checkpoint、日志、运行和修复脚本、中断尝试及调度历史。
- `data/criteria.csv`：5,152 条评分结果，包含原始 prompt、预期交付文件及判分理由。
- `data/outputs.csv`：全部 161 个 output 文件的路径、大小和 SHA-256。
- `data/runs.csv`：86 次运行的得分与报告索引。
- `lab_core/`、`pyproject.toml`、`uv.lock`：本次测评使用的框架、prompt 模板、依赖定义。
- `provenance.json`：来源、归档范围、缺失 output 列表和排除项。
- `archive_manifest.json`：归档文件大小与 SHA-256 校验清单。
- 批次目录中的 `presentation_before_update/`：本次页面修改前的原始 HTML、比较 JSON 和生成脚本；这些是历史快照，其相对链接保留原始位置语义。

排除了本地凭据、运行环境缓存、依赖安装目录、重复的 workspace skills 和进程锁；框架的原始 skills 保留在 `lab_core/`。未包含其他类别或其他测评批次。

## 重建与验证

重建报告只读取已有结果，不调用模型 API：

```sh
python3 results/batches/vc43-flash-haiku-gemini-20261203/build_comparison.py
python3 scripts/verify_archive.py
```

第一条命令验证原始输入和框架指纹，并重建总览与 86 份详细报告。第二条检查所有任务、原始 prompt、交付文件、评分数和 HTML 本地链接，同时确认原始评分与 output 指纹未变化。重建会更新报告生成时间，因此与发布时的 `archive_manifest.json` 文件指纹可能不同。

本仓库是测评结果快照。重新运行模型需要自行配置供应商及沙箱凭据，并承担相应 API 用量；本仓库不包含凭据。历史 runner 和修复脚本作为执行记录保留，运行前应检查其状态文件、路径与环境需求。

## 来源

基础框架及任务来自 [harveyai/harvey-labs](https://github.com/harveyai/harvey-labs)，基准提交为 `083789955c6739f7165edef17a5cfe6128f08deb`。本次测评使用的工作区更改由批次 `source_hashes.json` 记录；归档保留该版本代码。原始 MIT [LICENSE](LICENSE) 随附。模型名按网关和运行配置原样记录。
