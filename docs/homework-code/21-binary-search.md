---
icon: material/pencil-outline
---

# 作业 21：二分查找

给定一个长度为 n 的严格递增整数数组，以及 q 次查询。每次查询给出一个目标整数 target，请查找 target 在数组中的下标（从 0 开始）；如果数组中不存在该整数，输出 -1。

### 示例 1

输入：

```text
5 3
-3 0 4 7 12
4 10 -3
```

输出：

```text
2
-1
0
```

解析：数组下标从 0 开始，`4` 在下标 `2`，`10` 不在数组中输出 `-1`，`-3` 在下标 `0`。

### 示例 2

输入：

```text
1 2
42
42 0
```

输出：

```text
0
-1
```

### 提示

- 输入共三行：
    - 第一行两个正整数 n 和 q，用空格分隔，范围是 $1 \le n \le 10^5$，$1 \le q \le 10^5$
    - 第二行 n 个严格递增的整数 `a[0], a[1], ..., a[n - 1]`，用空格分隔，范围是 $-10^9 \le a[i] \le 10^9$
    - 第三行 q 个整数，用空格分隔，表示每次要查找的目标值 target，范围是 $-10^9 \le \text{target} \le 10^9$
- 输出共 q 行，每行一个整数，表示对应查询的下标（从 0 开始）或 `-1`，行末换行
- n 和 q 最大均可达 $10^5$，每次查询若从头到尾线性扫描，总操作次数可达 $10^{10}$ 级别，会超出 1 秒时间限制；利用数组严格递增的性质进行二分查找，单次查询只需比较对数次，总时间复杂度为 $O(q \log n)$
- 可以定义递归函数 `int binary_search(const int a[], int l, int r, int target)`，在区间 `[l, r]` 内查找 `target`：
    - 递归出口：当 `l > r` 时区间为空，说明未找到，返回 `-1`
    - 折半递归步骤：取中点 `mid = l + (r - l) / 2`（比 `(l + r) / 2` 更安全，可避免 `l + r` 溢出）
        - 若 `a[mid] == target`，返回 `mid`
        - 若 `a[mid] < target`，目标只可能在右半区间，递归返回 `binary_search(a, mid + 1, r, target)`
        - 若 `a[mid] > target`，目标只可能在左半区间，递归返回 `binary_search(a, l, mid - 1, target)`
- 数组长度为 $10^5$，在函数内部定义局部大数组可能触发栈溢出，建议将数组声明为全局数组（如 `int a[100005];`）
- 除结果外不用输出其他内容


## 提交和评测

!!! note "先自测，再提交"
    - 使用 IDE 写好代码，先在本机运行一遍样例
    - 所有样例通过后，再把代码粘贴到这里进行提交
    - 助教服务器的性能有限，建议先自测再提交
    - 2 分钟最多交 5 次，如果提交太频繁会被拒绝，稍后再提交即可

<div class="judge" id="judge" data-homework="作业21">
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
    - 编译参数：`-O2 -std=gnu23`
    - 每个测试点限时 1 秒
    - 每个测试点限制内存 256 MB

<script src="/assets/katex/katex.min.js"></script>
<script src="/assets/katex/auto-render.min.js"></script>
<script>renderMathInElement(document.querySelector('.md-content'));</script>
