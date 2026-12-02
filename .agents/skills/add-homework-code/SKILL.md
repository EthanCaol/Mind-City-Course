---
name: add-homework-code
description: "为课程站点和在线评测后端新增编程作业: 选题对齐, 确认规格, 生成 docs/homework-code/ 文档与 mkdocs.yml 导航, 配好 judge/problems/ 题目配置与测试点, 更新 selftest_logic 并在 isolate 沙箱和严格构建中完成验证. 当需要添加新的编程作业, 布置上机编程题或同步配置判题测试点时使用"
user-invocable: true
---

# 新增编程作业

把一道编程题从选题确认到站点页面、导航、判题测试点与沙箱自检完整落地。

## 1. 选题与规格确认

1. 查看 `docs/homework-code/` 已有题号与 `mkdocs.yml` 的 `nav -> 编程作业`，确定新作业的连续编号 `N` 与英文短横线文件名 `NN-slug.md`（如 `18-triangle-perimeter.md`）。
2. 如需选题参考，按教学章节读 `docs/coding/` 下对应题单与 `docs/material.md` 课程进度，避开与前面作业重复的知识点。
3. **修改 `docs/` 和 `mkdocs.yml` 前必须先向用户确认**（用户对上线时机敏感）：
   - 题目清单、编号与文件名
   - 关键规格歧义（例如单组输入还是范围遍历、输出格式、数据范围、小数保留位数）
   - 是直接写入 `docs/homework-code/` 与 `mkdocs.yml`，还是先暂存在站点外草稿目录

## 2. 编写作业页面

在 `docs/homework-code/NN-slug.md` 创建文档，遵循根 `AGENTS.md` 写作规范（平实说明文、正文不用 `**…**` 加粗、各篇之间不加超链接、不用 `#4` 当行号、列表/表格/代码块前必须留空行）：

1. Frontmatter 固定：
   ```yaml
   ---
   icon: material/pencil-outline
   ---
   ```
2. 标题与正文结构：
   - `# 作业 N：题名` + 1～3 句题意说明
   - `### 示例 1`、`### 示例 2`（输入、输出使用 ` ```text `，必要时附简短解析）
   - `### 提示`：写清输入格式、数据范围（防溢出类型如 `long long`）、输出格式与行末换行、建议拆分的函数签名（如 `double dist(...)`、`int is_prime(...)`）、边界情况，末条统一写 `- 除结果外不用输出其他内容`
3. 评测区块（`data-homework` 与 `judge/problems/` 目录名必须一致，不含空格）：
   ```html
   ## 提交和评测

   !!! note "先自测，再提交"
       - 使用 IDE 写好代码，先在本机运行一遍样例
       - 所有样例通过后，再把代码粘贴到这里进行提交
       - 助教服务器的性能有限，建议先自测再提交
       - 2 分钟最多交 5 次，如果提交太频繁会被拒绝，稍后再提交即可

   <div class="judge" id="judge" data-homework="作业N">
     <div class="judge__bar">
       <label class="judge__label" for="judge-id">你的学号：</label>
       <input id="judge-id" class="judge__id" type="text" inputmode="numeric" autocomplete="off" maxlength="11" placeholder="11位学号">
       <button id="judge-submit" type="button">提交</button>
     </div>

     <div class="judge__editor">
       <pre class="judge__gutter" id="judge-gutter" aria-hidden="true"></pre>
       <pre class="judge__highlight" id="judge-highlight" aria-hidden="true"></pre>
       <textarea id="judge-code" class="judge__code" spellcheck="false" placeholder="// 在这里粘贴你的代码"></textarea>
     </div>

     <p class="judge__progress" id="judge-progress" hidden></p>
     <p class="judge__error" id="judge-error" hidden></p>
     <p class="judge-summary" id="judge-summary" hidden></p>

     <div class="judge__compile" id="judge-compile-error" hidden>
       <p>编译未通过，报错信息如下：</p>
       <pre></pre>
     </div>

     <div id="judge-cases" hidden></div>
   </div>
   ```
4. `!!! note "判题环境"`：写明 Ubuntu-26.04、GCC 15.2.0、实际编译参数（默认 `-O2 -std=gnu23`，若该题启用了 `-lm` 等库参数则如实写上）、限时 1 秒、限制内存 256 MB。
5. **按需引入 KaTeX**：`mkdocs.yml` 未全局挂载 KaTeX 脚本。只有页面里用到了 `$...$` 或 `$$...$$` 公式时，才在文件最末尾加上：
   ```html
   <script src="/assets/katex/katex.min.js"></script>
   <script src="/assets/katex/auto-render.min.js"></script>
   <script>renderMathInElement(document.querySelector('.md-content'));</script>
   ```

## 3. 更新站点导航

在 `mkdocs.yml` 的 `nav -> 编程作业` 下按顺序追加：

```yaml
      - 作业N：题名: homework-code/NN-slug.md
```

## 4. 生成判题配置与测试点

后端 `judge/server.py` 通过 `list_problems()` 自动扫描 `judge/problems/`，新增目录即可被识别。

1. 创建目录 `judge/problems/作业N/cases/public/`。
2. 写入 `judge/problems/作业N/problem.json`：
   ```json
   {
     "title": "作业 N：题名",
     "compile_flags": ["-O2", "-std=gnu23", "-Wall", "-DONLINE_JUDGE"],
     "run_limits": {
       "time_s": 1,
       "wall_time_s": 3,
       "cg_mem_kb": 262144,
       "mem_kb": 524288
     }
   }
   ```
   - 若题目需要 `<math.h>` 数学库函数，在 `compile_flags` 末尾加入 `"-lm"`（`judge/judger.py` 会把 `-l*` 参数分离放到 `main.c` 之后，避免 GNU `ld` 报 `undefined reference`）。
3. 设计测试点（一般 10 组，`01.in`/`01.out` ～ `10.in`/`10.out`）：
   - 前 1～2 组尽量与页面示例一致，便于学生核对
   - 覆盖最小/最大边界、全 0 / 特殊值、防 `int` 溢出的 `long long` 用例、防 $O(n)$/$O(b)$ 暴力超时的大规模用例
   - **必须用标准 C 参考解法编译运行生成 `.out`**，不要手写或仅用 Python 算输出；编译命令与题目 `compile_flags` 保持一致（`-l*` 放在源文件路径之后）
   - **浮点题避开舍入边界**：`judge/compare.py` 是严格逐行文本比对，须固定小数位数（如 `%.2f`），并用脚本检查每个测试点的精确值距离 `.xx5` 舍入边界至少 `0.02`（即 `abs((val * 100 % 1) - 0.5) >= 0.02`），避免因 `double` 精度误差误判

## 5. 更新逻辑自检断言

编辑 `judge/tools/selftest_logic.py` 的 `test_problem()`，将 `"作业N"` 补进 `"题目 · 题目列表"` 断言列表中（未更新会导致逻辑自检失败）。

## 6. 验证与服务同步

1. **文档严格构建验证**（构建产物不要放 `/tmp`，tmpfs 仅 966M，用 `/var/tmp` 并及时清理）：
   ```bash
   mkdocs build --strict -d /var/tmp/mind-city-test-site && rm -rf /var/tmp/mind-city-test-site
   ```
2. **逻辑自检**：
   ```bash
   python3 -m judge.tools.selftest_logic
   ```
3. **真实 `isolate` 沙箱端到端验证**：确认 `judge_ready()` 为 `True`，通过 `BoxPool` 和 `judge_submission` 对每道新题的参考 C 代码跑完所有测试点，确保全部返回 `AC`。
4. **重启判题服务（按需）**：若修改了 `judge/` 代码或确认后台缓存，执行 `systemctl --user restart mind-city-judge` 并检查 `systemctl --user is-active mind-city-judge` 为 `active`。
5. **交付收尾**：不擅自 `git commit` 或 `push`；向用户列出改动文件与验证结果，等待用户确认后再按 `push` skill 提交与部署。

## 7. 生成微信群通知

新作业部署上线或用户要求生成群通知时，按以下纯文本格式输出（不加 Markdown 标记，方便直接复制到微信群）；中间按知识点主题分组列出本次新增作业：

```text
同学们，大家记得完成并提交一下新发布的编程作业

网站：https://mind-city.com
位置：左侧菜单 → 编程作业

<主题分组 1>
作业X：<题名>
作业Y：<题名>

<主题分组 2>
作业Z：<题名>

粘贴代码提交后，页面下方会显示每个测试点的结果
如果所有测试点都通过，会自动登记同学的该作业已完成

作业的实时完成情况：https://mind-city.com/homework-code/completion
```

- 题目行格式为 `作业N：题名`（冒号后不加空格），例如 `作业18：三角形周长`。
- 若用户指定写入草稿文件（如 `demo.md`），写完后注意不要将该草稿文件提交进 git。
