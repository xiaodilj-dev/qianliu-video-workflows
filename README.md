# 短剧分镜预算与单镜头试拍

在 Dify 里估算短剧镜头预算，可从应用市场安装 [Shot Budget & Receipts](https://marketplace.dify.ai/plugin/xiaodilj-dev/qianliu_shot_check)。[下载分镜预算工作流（YAML）](https://raw.githubusercontent.com/xiaodilj-dev/qianliu-video-workflows/15833c95f5b7eb4758c0c36da56597a5a5556b99/muse-shot-quote.yml)，在 Dify 工作室导入后点「试运行」。估价需联网读取千流公开单价，无需密钥，也不会创建收费任务。想试拍时，先看 [Muse 竖屏样片、账单和操作步骤](https://www.plusapi.cn/news/focus/458)，再决定是否提交一条付费请求。

手里已有分镜图、正在挑选视频模型，或只想先算重拍预算，可以从制作环节选一个入口。

| 手头的任务 | 文件和用法 |
| --- | --- |
| 在 Zotero 给后期团队翻译英文剪辑单 | 下载[单页 PDF](./north-pier-edit-notes.pdf)，用三个时间码、48 帧特写和叠化指令核对译文，再按[试译指南](https://www.plusapi.cn/news/focus/327)查这一页的实际扣费。 |
| 给剪辑已采用的镜头另配旁白 | [用一条四秒字幕试音，并按同一份稿核对整集配音成本](https://www.plusapi.cn/news/focus/314)。先听人名、数字和尾音。若用 MiniMax Speech 2.8 比价，千流账单取计费字符，Replicate 取输入 token；把弃用与重配的净扣费也摊入最终采用的分钟数。 |
| 用同一张图验收 Veo 3.1 Fast 的动作和声音 | 在 Postman 里导入[单镜头集合](https://raw.githubusercontent.com/xiaodilj-dev/qianliu-video-workflows/217553d163f351c79241fb3b527291a5f0286255/%E5%8D%83%E6%B5%81%20Veo%203.1%20%E9%A6%96%E5%B8%A7%E8%AF%95%E6%8B%8D.postman_collection.json)，把[示例首帧](https://raw.githubusercontent.com/xiaodilj-dev/qianliu-video-workflows/f069d21a245bf35c36fa88f80c615c0cc3f6b787/veo-first-frame-tap.png)选为第二条请求的 `input_reference`。画面应只有一次落球，听敲击声是否和触点同步。[八秒试拍与费用](https://www.plusapi.cn/news/focus/305) |
| 核对 Toonflow 或 ComfyUI 的 Seedance 旧任务 | 请保留原任务编号，通过[历史任务与账单说明](https://www.plusapi.cn/news/focus/229)核对。千流暂停该线路的新试拍和充值引导。新项目请参阅[火山方舟视频生成文档](https://docs.volcengine.com/docs/ark/video-generation-tutorial?lang=zh)。 |
| 给一批 H3 镜头报价 | [打开 100 个五秒镜头的预算算例](https://xiaodilj-dev.github.io/qianliu-video-workflows/?example=h3-100-shots)，修改生成次数与采用数即可查看单个采用镜头的成本。试算无需注册或密钥。 |
| 用 AI Story 试画一格文字分镜 | [配置 Seedream 5.5 并核对单张费用](#ai-story-试一张分镜)。用同一张底图确定构图，再决定是否生成整批。 |
| 在 n8n 给 MiniMax H3 镜头做预算 | [下载预算工作流](https://raw.githubusercontent.com/xiaodilj-dev/qianliu-video-workflows/main/shot-budget.json)。本机试算可直接运行，下面有预算超额与实际扣费的核对示例。也可[下载离线预算包](https://xiaodilj-dev.github.io/qianliu-video-workflows/short-drama-budget-20261207.zip)，解压后在浏览器打开 `index.html`，填写镜头数、重拍次数和每条秒数。 |
| 已经试过两条线路，准备选一家做下一批 | [下载视频试片对账表（Excel）](https://raw.githubusercontent.com/xiaodilj-dev/qianliu-video-workflows/6dcfbb3a87c44c9e982aaaabe3bd04c67813f955/shot-trial-comparison.xlsx)。填入各自的净扣费、生成秒数和最终采用秒数，就能算出每秒成片成本。表里是虚构样例，可在本机替换。 |
| 在 Photoshop 改一张方形分镜的背景 | [复制 WebHelper 的 Seedream 5.5 配置](#photoshop-方形选区改图)，选区作为单张参考图提交，出图后与原稿比较。 |
| 先看美术软件能否接收分层 PSD | [下载三层 PSD 校验包和离线转换脚本](https://github.com/xiaodilj-dev/qianliu-video-workflows/raw/a79fd85b2a962a32dda443f37334304a84397d64/qianliu-layer-check-v2.zip)，解压打开 `layer-check.psd`。也可按包内说明，从同一份清单和三张 PNG 重新导出 PSD。隐藏标题、移动标靶，与包内参考图对照。只读旧式名称的合成工具可用 Layer 01、02、03 分别定位底图、标靶和标题。图形为程序绘制的测试素材。要用自己的海报试拆并核对费用，见[单张试用指南](https://www.plusapi.cn/news/focus/262)。 |

千流 API 维护这些文件。下载和本地预算试算免费。发送生成请求会使用自己账户的额度，参考图随请求提交。已有实际制作计划的团队可按[模型、分辨率、秒数和预计月用量核价](https://www.plusapi.cn/#team-quote)。

**Try one Veo shot.** In Postman, import the [collection JSON](https://raw.githubusercontent.com/xiaodilj-dev/qianliu-video-workflows/217553d163f351c79241fb3b527291a5f0286255/%E5%8D%83%E6%B5%81%20Veo%203.1%20%E9%A6%96%E5%B8%A7%E8%AF%95%E6%8B%8D.postman_collection.json) and save your own Discounted-Gemini-2 token in the local Vault as `qianliu-veo-key`. Attach the [sample PNG](https://raw.githubusercontent.com/xiaodilj-dev/qianliu-video-workflows/f069d21a245bf35c36fa88f80c615c0cc3f6b787/veo-first-frame-tap.png) to request 2. Sending that request starts a paid eight-second Fast render (0.1075 USD in account credits at the November 29 rate). Use request 3 with the returned ID to check the same shot.

The Seedance examples are retained for existing job and billing records. Qianliu has paused new pilots for that route. For new Seedance projects, use the [official Volcengine guide](https://docs.volcengine.com/docs/ark/video-generation-tutorial?lang=zh). The H3 budget works offline.

## AI Story 试一张分镜

1. 在自己管理的 AI Story 实例打开模型配置，选「内置厂商导入 → New API 网关 → 文生图」。API 地址填完整的 `https://www.plusapi.cn/v1/images/generations`，API Key 填自己的 `doubao-image-2` 分组令牌。点击「拉取模型列表」，选 `doubao-seedream-5-5-261028`。
2. 先选一格文字分镜，只出一张。例如设为 1080×1920，提示词写「雨后的空站台，远端一盏暖灯，竖版，无文字」，参考图留空。生成会计费。客户端缺省尺寸可能为 1024×1024，提交前核对这次任务的宽高。
3. 保存返回的底图，在千流使用日志核对型号及扣费。11 月 29 日的公开价下，一张无参考图、实际输出 1080×1920 的分镜预计 **0.0221 美元额度**。12 格分镜各出一张，另重做两张，同规格共计 14 张，预算为 **0.3094 美元额度**。

设置和字段已与 [AI Story 厂商配置](https://github.com/xhongc/ai_story/blob/eecfb90b6ed93ace5b1e122c606a2cb45a4e1e16/backend/apps/models/vendor_catalog.py)及[文生图执行器](https://github.com/xhongc/ai_story/blob/eecfb90b6ed93ace5b1e122c606a2cb45a4e1e16/backend/core/ai_client/executors/openai_images_generation_executor.py)核对，尚未在该客户端完成付费实测。[查看当前分组价](https://www.plusapi.cn/pricing?keyword=doubao-seedream-5-5-261028) · [单张请求和账单示例](https://www.plusapi.cn/news/focus/262)

## Photoshop 方形选区改图

美术已有一张方形分镜，想保留主体、只换背景色时，可以把这块选区作为一张参考图送给 Seedream 5.5。此配置适用于 FromPS / ToPS 的 WebHelper 图生图模式。提交时，选区像素和提示词会发送到千流，再交给上游模型处理。

1. 从 PhotoshopHelper 显示的设置目录打开 `providers.user.json`，将下方整个对象追加到原有 `providers` 数组，保留其他条目。把自己的 `doubao-image-2` 分组令牌设为 Helper 本机环境变量 `QIANLIU_API_KEY`，重启 Helper。模型列表会隐藏缺少令牌的配置。
2. 用自己有权处理的素材画一个方形选区，发给 WebHelper，选「千流 Seedream 5.5 · 方形选区改图」。数量设为 **1**。试样提示词可写「只把背景改成蓝灰色，保留主体轮廓、朝向和原有文字」。这个配置整块重绘方形选区，输出为 2048×2048。
3. 检查主体边缘和文字是否保留，再决定是否贴回原稿。11 月 29 日分组价下，一张输入加一张 2048×2048 输出预计用 **0.04754 美元额度**（0.00884 + 0.03870）。点击再次生成或把数量调高会增加生成请求。实际扣费以千流使用日志为准。

<details>
<summary>复制 WebHelper 的供方配置（JSON 对象）</summary>

```json
{
  "id": "qianliu_seedream55_square_edit",
  "name": "千流 Seedream 5.5 · 方形选区改图",
  "generation_modes": [
    "i2i"
  ],
  "tags": {
    "provider": "qianliu",
    "family": "seedream"
  },
  "image_format": "data_uri",
  "mask_handling": {
    "supported": false,
    "required": false
  },
  "max_reference_images": 1,
  "supports_negative_prompt": false,
  "english_only": false,
  "allowed_aspect_ratios": [
    "1:1"
  ],
  "parameters": [],
  "request_config": {
    "endpoint_url": "https://www.plusapi.cn/v1/images/generations",
    "method": "POST",
    "single_image_per_request": true,
    "headers": {
      "Content-Type": "application/json",
      "Authorization": "Bearer {{env:QIANLIU_API_KEY}}"
    },
    "body_template": {
      "model": "doubao-seedream-5-5-261028",
      "prompt": "{{prompt}}",
      "image": "{{source_image}}",
      "size": "2048x2048",
      "response_format": "url"
    }
  },
  "response_config": {
    "$ref": "sync",
    "params": {
      "format": "url",
      "extract": [
        {
          "path": "data",
          "mode": "array",
          "item_path": "url"
        }
      ]
    }
  }
}
```

</details>

已按插件配置规范与千流接口核对字段，并用虚构数据检查请求和返回路径。实际付费图像质量需用自己的素材评估。[插件配置规范](https://github.com/dgl-10/PhotoshopPlugin/blob/main/PhotoshopHelper/Providers_Configuration_Guide.md) · [千流图片接口](https://docs.plusapi.cn/reference/v1/images/generations?leaf=g%3A328094105) · [当前分组价](https://www.plusapi.cn/pricing?keyword=doubao-seedream-5-5-261028)

## 在 n8n 中核对一张分镜表的生成预算

剪辑师给了三个镜头，制片预留 3 美元。其中两个镜头各允许生成两次。把时长、分辨率和次数放进工作流，就能在试拍前看到首轮金额、重拍预留和整批支出。试算在自己的 n8n 中完成，无需密钥，运行时不向模型发送请求。

[下载 n8n 工作流 JSON](https://raw.githubusercontent.com/xiaodilj-dev/qianliu-video-workflows/main/shot-budget.json)

## 使用方法

1. 在 n8n 的空白工作流中，通过菜单选择 **Import from File**，打开下载的 JSON。
2. 双击 **Enter shot list, rates and cap**。在 JSON 中填写项目名、美元预算 `budgetUsd`、对应分辨率的每秒美元单价 `usdPerSecond`，以及分镜列表 `shots`。每行需要唯一的 `shotId`、分辨率 `preset`、每条输出秒数 `seconds` 和预计最多计费次数 `maxTakes`。次数包括首拍。
3. 点击 **Execute workflow**。在 **Price first takes and retakes** 查看首拍金额、重拍预留和预算余额。整批都在预算内时，**Release one budgeted item per shot** 输出逐镜清单。超额、重复镜号或缺少必要字段时，打开 **Hold batch for review** 查看原因，改好后可以重新试算。

| 示例镜号 | 分辨率 | 每条秒数 | 最多计费次数 | 预计最高费用（美元） |
| --- | --- | ---: | ---: | ---: |
| S010 | 768P | 5 | 2 | 0.7800 |
| S020 | 2K | 6 | 2 | 1.5216 |
| S030 | 768P | 4 | 1 | 0.3120 |

按示例单价，三个镜头各生成一次需 1.4628 美元，重拍预留为 1.1508 美元，共 2.6136 美元。将预算从 3.00 改成 2.60 美元再运行，整批会进入复核，超额 0.0136 美元。

适用范围是 MiniMax-H3 的纯文生视频，每条 4–15 秒。示例采用 2026 年 11 月 26 日千流 Hailuo-2 分组公示的每秒价，768P 为 0.0780 美元，2K 为 0.1268 美元。估算按输入的秒数计算。请在出预算前更新单价，成片后按实际输出时长和账单核对。带参考素材的额外计费另算。[分组公开价目](https://www.plusapi.cn/pricing?keyword=MiniMax-H3)

由千流 API 运营方维护。文件已在 n8n 2.49.7 的独立本地实例导入并运行，核对了预算内、超额、重复镜号与重复执行。需要试拍时，可另行使用自己的千流令牌创建一条付费任务，再按同一任务编号查询结果。[单镜头试拍说明](https://xiaodilj-dev.github.io/qianliu-video-workflows/#h3-postman)


## Run the shot estimate in n8n

1. [Download the workflow JSON](https://raw.githubusercontent.com/xiaodilj-dev/qianliu-video-workflows/main/shot-budget.json). In a blank n8n workflow, choose **Import from File**. The estimate runs locally without an API key.
2. Open **Enter shot list, rates and cap**. Set the project budget, the per-second rate for each resolution, and the duration and maximum takes for each shot. Count the first take in that maximum.
3. Choose **Execute workflow**. The sample reserves $1.4628 for first takes and $1.1508 for retakes. A $3.00 cap releases all three shots. With a $2.60 cap, open **Hold batch for review** to see the $0.0136 overrun.

## 用已生成的镜头核对费用 / Reconcile completed takes

[下载 n8n 费用核对工作流（JSON）](https://raw.githubusercontent.com/xiaodilj-dev/qianliu-video-workflows/main/shot-cost-review.json)。在 n8n 里选择 `Import from File` 后直接运行示例。最后一个节点的 `Binary` 输出是一份 Excel 表，列有三个镜头的首拍和重拍预算。示例可以离线运行。

有实际拍摄记录后，在对应分镜的 `receipts` 中加入任务编号，例如 `[{"taskId":"1234567890123456789","chargedUsd":null}]`。将示例编号换成自己的，保留引号。在 `Read existing H3 receipt` 节点选择创建任务时所用令牌的 `Bearer Auth` 凭据，再运行一次。工作流每次只查询已有编号。把使用日志里这次拍摄的实际美元扣费填进 `chargedUsd`，表中就能比较扣费和按输出秒数计算的估价。带参考素材、仍在生成或缺少用量的镜头会标明原因，估价留空。MiniMax 的查询窗口为最近七天。[任务状态文档](https://platform.minimax.cn/docs/api-reference/video-generation-v2-query)

In n8n, import the [receipt reconciliation workflow](https://raw.githubusercontent.com/xiaodilj-dev/qianliu-video-workflows/main/shot-cost-review.json) and run the sample to download the Excel budget from the final node’s `Binary` output. To reconcile your own takes, enter each existing task ID as a quoted string under its shot, choose the original token’s Bearer Auth credential, and enter its USD charge from your usage log when available. The workflow checks each listed ID once. It estimates completed text-only takes with sufficient usage data and flags the rest for review.

### 用分镜表安排下一轮 / Plan the next shoot day

用四行虚构分镜练习一次预算审批。把 JSON 导入 n8n 后直接运行，无需密钥。1 美元上限能容纳第一和第三个镜头，合计估价 0.702 美元，工作流不会提交渲染。交换前两行再运行一次，看看高优先级的 2K 镜头会给其他镜头留下多少预算。

[Watch the narrated walkthrough (MP4, 1 min 54 sec)](https://github.com/xiaodilj-dev/qianliu-video-workflows/raw/8e88e56e4ed4d74ee5210ea381115e74dc843c29/n8n-shot-budget-walkthrough.mp4) · [Download the practice pack (workflow, shot sheet, actual XLSX, video and captions)](https://github.com/xiaodilj-dev/qianliu-video-workflows/raw/8e88e56e4ed4d74ee5210ea381115e74dc843c29/n8n-shot-budget-practice.zip). Import the JSON and run the fictional sheet without credentials. Compare your workbook with the supplied output before using your own project rates.

在 `Enter shot list, rates and cap` 填入本项目预算和费率。从制片表复制下列七列（含表头），粘贴到 `Paste rows from your spreadsheet` 的文本框。为同一镜头填写多条实拍记录时，每条占一行，重复该镜头的设置。任务编号列先设为文本。

```tsv
shotId	preset	seconds	maxTakes	decision	taskId	chargedUsd
S010	768P	5	2	first		
S020	2K	6	1	hold		
```

`first` 表示首拍，`retake` 表示剪辑师要求再拍一次，`accepted` 表示镜头验收通过，`hold` 或 `review` 表示等候决定。填全项目已建任务，按账单填写美元实扣。任一任务尚在处理、查询失败或缺少实扣时，工作簿暂停新建议。其余情况下按分镜顺序为每个合格镜头最多预留一次预计费用，超过剩余预算的镜头会标出原因。工作流只读回执，实际下单由制片人决定。

Paste the seven columns above into **Paste rows from your spreadsheet**. The first appearance of each shot sets its priority. Leave both trailing cells empty for new shots. Record every existing take, enter verified charges from the USD ledger, and set the editor’s decision. In the Excel report, **nextAction** explains which shots can be proposed for one more take and **afterProposalUsd** shows what would remain. Add newly created task IDs before planning another pass.

### Try one paid shot / 试拍一个镜头

也可以在 n8n 内试拍。[下载单镜头工作流](https://raw.githubusercontent.com/xiaodilj-dev/qianliu-video-workflows/main/single-shot.json)，在空白工作流中选择 **Import from File**。默认的 `preview` 只展示请求和预算。决定生成时，在两个 HTTP 节点选择同一个 **Bearer Auth** 凭据，填入自己的千流 Hailuo-2 令牌。在输入节点将 `action` 改成 `create`，执行一次并保存回执中的 `task_id`。随后将 `action` 改为 `status`，把编号作为字符串填入 `taskId`，保存后用这个模式查询进度。提交超时先查任务记录。每次执行 `create` 都可能产生一笔新的生成费用。

**To run it in n8n**, [import the single-shot workflow](https://raw.githubusercontent.com/xiaodilj-dev/qianliu-video-workflows/main/single-shot.json). Start in `preview` to inspect the payload locally. Select the same Hailuo-2 **Bearer Auth** credential in both HTTP nodes. Execute `create` once, copy the returned `task_id`, then switch to `status`, paste the ID into `taskId` as a string, and save. You can repeat `status` to check that render. The default preview and the create, query and error paths were checked in n8n 2.49.7 using a local API fixture. A live render needs your funded account.

At the sample Hailuo-2 rate, one 5-second 768P text-to-video render is estimated at **$0.39**. Check the [current MiniMax-H3 rates](https://www.plusapi.cn/pricing?keyword=MiniMax-H3) before running it. If you use Qianliu, [create an account / 注册千流](https://www.plusapi.cn/register?channel=c_ipvbujr0), then create a Hailuo-2 token in your account. In the [MiniMax H3 Postman collection](https://www.postman.com/qianliuapi-5737669/qianliu-api-developer-quickstart/collection/5nwixjg/api-minimax-h3), send the create request once and save the task ID. Use the same ID to check progress. Sending another create request can start a second paid render.
