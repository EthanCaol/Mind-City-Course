---
icon: material/pencil-outline
---

# 作业 22：快速幂

从键盘读入三个整数 a、b、p，计算 $a^b \bmod p$ 的结果。

### 示例 1

输入：

```text
2 10 1000
```

输出：

```text
24
```

解析：$2^{10} = 1024$，对 `1000` 取余得 `24`。

### 示例 2

输入：

```text
3 0 5
```

输出：

```text
1
```

### 提示

- 输入一行三个整数 a、b、p，用空格分隔；范围是 $0 \le a \le 10^9$，$0 \le b \le 10^9$（a 和 b 不同时为 0），$1 \le p \le 10^9$
- 输出一行一个整数，表示 $a^b \bmod p$ 的结果，行末换行
- b 最大可达 $10^9$，用循环连乘 b 次会超时，要用折半求幂把计算次数降到对数级
- 可以定义递归函数 `long long qpow(long long a, long long b, long long p)`：
    - 当 `b == 0` 时返回 `1 % p`
    - 先递归计算 `half = qpow(a, b / 2, p)`
    - 如果 b 是偶数，返回 `half * half % p`；如果 b 是奇数，返回 `half * half % p * (a % p) % p`
- 两个最大接近 $10^9$ 的数相乘会超过 `int` 的范围，变量和函数参数都使用 `long long`，格式符用 `%lld`
- 注意当 `p == 1` 时任何整数对 1 取余都为 0，因此 `b == 0` 时返回 `1 % p` 而不是直接返回 1
- 除结果外不用输出其他内容


## 提交和评测

!!! note "先自测，再提交"
    - 使用 IDE 写好代码，先在本机运行一遍样例
    - 所有样例通过后，再把代码粘贴到这里进行提交
    - 助教服务器的性能有限，建议先自测再提交
    - 2 分钟最多交 5 次，如果提交太频繁会被拒绝，稍后再提交即可

<div class="judge" id="judge" data-homework="作业22">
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
