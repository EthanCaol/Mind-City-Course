---
icon: material/pencil-outline
---

# 作业 24：数组最值

实现一个函数，通过指针参数一次性返回整数数组中的最小值和最大值。

### 函数接口

```c
void find_minmax(const int *a, int n, int *min_val, int *max_val);
```

其中 `a` 为数组首元素地址，`n` 为数组长度（1 <= n <= 100000）。请将数组中的最小值存入 `*min_val`，最大值存入 `*max_val`。

### 示例 1

输入：

```text
5
3 1 9 -2 7
```

输出：

```text
-2 9
```

### 示例 2

输入：

```text
1
42
```

输出：

```text
42 42
```

### 提示

- 本题为函数题，只需提交 `find_minmax` 函数的实现（如需使用标准库宏或函数可自行写 `#include`），不要定义 `main` 函数
- 在本机 IDE 自测时，可以自己写一个临时的 `main` 函数读入数组并调用 `find_minmax`，确认无误后再只把 `find_minmax` 粘贴到这里提交
- 数组元素范围在 `-10^9` 到 `10^9` 之间，使用 `int` 即可
- 注意 `n = 1` 时最小值和最大值都是 `a[0]`
- 除结果外不用输出其他内容


## 提交和评测

!!! note "先自测，再提交"
    - 使用 IDE 写好代码，先在本机运行一遍样例
    - 所有样例通过后，再把代码粘贴到这里进行提交
    - 助教服务器的性能有限，建议先自测再提交
    - 2 分钟最多交 5 次，如果提交太频繁会被拒绝，稍后再提交即可

<div class="judge" id="judge" data-homework="作业24">
  <div class="judge__bar">
    <label class="judge__label" for="judge-id">你的学号：</label>
    <input id="judge-id" class="judge__id" type="text" inputmode="numeric" autocomplete="off" maxlength="11" placeholder="11位学号">
    <button id="judge-submit" type="button">提交</button>
  </div>

  <div class="judge__editor">
    <pre class="judge__gutter" id="judge-gutter" aria-hidden="true"></pre>
    <pre class="judge__highlight" id="judge-highlight" aria-hidden="true"></pre>
    <textarea id="judge-code" class="judge__code" spellcheck="false" placeholder="// 不需要写 main 函数&#10;// 默认也不用写头文件&#10;// 只需实现下面这个函数&#10;//&#10;// void find_minmax(const int *a, int n, int *min_val, int *max_val) {&#10;//&#10;// }"></textarea>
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
