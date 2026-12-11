---
icon: material/pencil-outline
---

# 作业 28：子串查找

实现一个返回指针的函数，在主串 `s` 中查找子串 `t` 第一次出现的位置。若找到，返回指向 `s` 中该位置起始字符的指针；若未找到，返回 `NULL`；若 `t` 为空串 `""`，返回 `s`。

### 函数接口

```c
const char *my_strstr(const char *s, const char *t);
```

其中 `s` 和 `t` 均为以 `'\0'` 结尾的字符串（长度均不超过 1000）。评测程序会调用 `my_strstr(s, t)`，若返回非空指针则输出 `pos - s`（即 0 起始下标），若返回 `NULL` 则输出 `-1`。

### 示例 1

输入：

```text
hello world
world
```

输出：

```text
6
```

### 示例 2

输入：

```text
ababcab
abd
```

输出：

```text
-1
```

### 提示

- 本题为函数题，只需提交 `my_strstr` 函数的实现，不要定义 `main` 函数
- 若在代码中使用 `NULL`，请记得加上 `#include <stddef.h>`（或使用 C23 关键字 `nullptr`）
- 禁止直接调用标准库函数 `strstr`，请用字符指针自行实现匹配过程
- 注意 `t` 为空串时应直接返回 `s`，以及 `t` 的长度大于 `s` 时的边界情况
- 除结果外不用输出其他内容


## 提交和评测

!!! note "先自测，再提交"
    - 使用 IDE 写好代码，先在本机运行一遍样例
    - 所有样例通过后，再把代码粘贴到这里进行提交
    - 助教服务器的性能有限，建议先自测再提交
    - 2 分钟最多交 5 次，如果提交太频繁会被拒绝，稍后再提交即可

<div class="judge" id="judge" data-homework="作业28">
  <div class="judge__bar">
    <label class="judge__label" for="judge-id">你的学号：</label>
    <input id="judge-id" class="judge__id" type="text" inputmode="numeric" autocomplete="off" maxlength="11" placeholder="11位学号">
    <button id="judge-submit" type="button">提交</button>
  </div>

  <div class="judge__editor">
    <pre class="judge__gutter" id="judge-gutter" aria-hidden="true"></pre>
    <pre class="judge__highlight" id="judge-highlight" aria-hidden="true"></pre>
    <textarea id="judge-code" class="judge__code" spellcheck="false" placeholder="// 不需要写 main 函数&#10;// 默认也不用写头文件（用到 NULL 时可加 #include &lt;stddef.h&gt;）&#10;// 只需实现下面这个函数&#10;//&#10;// const char *my_strstr(const char *s, const char *t) {&#10;//&#10;// }"></textarea>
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
