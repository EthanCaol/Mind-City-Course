---
icon: material/pencil-outline
---

# 作业 18：三角形周长

从键盘读入平面上 3 个点的坐标，计算并输出这 3 个点组成的三角形的周长。

### 示例 1

输入：

```text
0 0
3 0
0 4
```

输出：

```text
12.00
```

### 示例 2

输入：

```text
0 0
1 1
2 0
```

输出：

```text
4.83
```

### 提示

- 输入 3 行，每行两个实数 x 和 y，用空格分隔，表示一个点的坐标（绝对值不超过 1000，保证三点不共线）
- 输出一行，三角形周长保留两位小数，行末换行
- 可以定义一个计算两点间距离的函数 `double dist(double x1, double y1, double x2, double y2)`，在 `main` 里调用 3 次并把三边长度相加
- 坐标使用 `double` 存储，`scanf` 读入 `double` 时格式符要用 `%lf`，`printf` 输出保留两位小数用 `%.2f`
- 求平方根需要包含 `<math.h>` 并调用 `sqrt` 函数
- 除结果外不用输出其他内容


## 提交和评测

!!! note "先自测，再提交"
    - 使用 IDE 写好代码，先在本机运行一遍样例
    - 所有样例通过后，再把代码粘贴到这里进行提交
    - 助教服务器的性能有限，建议先自测再提交
    - 2 分钟最多交 5 次，如果提交太频繁会被拒绝，稍后再提交即可

<div class="judge" id="judge" data-homework="作业18">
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


!!! note "判题环境"

    判题用的是服务器的 `isolate` 沙箱：

    - 操作系统：Ubuntu-26.04
    - 编译器：GCC 15.2.0
    - 编译参数：`-O2 -std=gnu23 -lm`
    - 每个测试点限时 1 秒
    - 每个测试点限制内存 256 MB
