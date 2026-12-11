---
icon: material/pencil-outline
---

# 作业 29：函数指针统计

实现一个通用归约函数，接收一个整数数组以及一个指向二元运算函数的指针 `op`，从 `a[0]` 开始依次把当前累计结果与后续元素传给 `op`，最终返回整个数组的汇总结果。

### 函数接口

```c
int aggregate(const int *a, int n, int (*op)(int, int));
```

其中 `a` 为数组首地址，`n` 为数组长度（1 <= n <= 1000），`op` 为指向二元函数的指针（接收两个 `int`，返回一个 `int`）。计算过程等价于：先令 `res = a[0]`，再对 `i = 1` 到 `n - 1` 依次执行 `res = op(res, a[i])`，最后返回 `res`。

### 示例 1

输入（第一行为运算编号与数组长度，第二行为数组元素；编号 1 表示求和）：

```text
1 5
1 2 3 4 5
```

输出：

```text
15
```

### 示例 2

输入（编号 2 表示求最大值）：

```text
2 5
3 -1 9 4 2
```

输出：

```text
9
```

### 提示

- 本题为函数题，只需提交 `aggregate` 函数的实现，不要定义 `main` 函数
- 评测程序内含多种不同的二元运算函数（不仅限于示例中的求和与求最大值），因此不能在 `aggregate` 里写死运算逻辑，必须通过函数指针 `op(res, a[i])` 进行调用
- 注意 `n = 1` 时循环不执行，直接返回 `a[0]`
- 除结果外不用输出其他内容


## 提交和评测

!!! note "先自测，再提交"
    - 使用 IDE 写好代码，先在本机运行一遍样例
    - 所有样例通过后，再把代码粘贴到这里进行提交
    - 助教服务器的性能有限，建议先自测再提交
    - 2 分钟最多交 5 次，如果提交太频繁会被拒绝，稍后再提交即可

<div class="judge" id="judge" data-homework="作业29">
  <div class="judge__bar">
    <label class="judge__label" for="judge-id">你的学号：</label>
    <input id="judge-id" class="judge__id" type="text" inputmode="numeric" autocomplete="off" maxlength="11" placeholder="11位学号">
    <button id="judge-submit" type="button">提交</button>
  </div>

  <div class="judge__editor">
    <pre class="judge__gutter" id="judge-gutter" aria-hidden="true"></pre>
    <pre class="judge__highlight" id="judge-highlight" aria-hidden="true"></pre>
    <textarea id="judge-code" class="judge__code" spellcheck="false" placeholder="// 不需要写 main 函数&#10;// 默认也不用写头文件&#10;// 只需实现下面这个函数&#10;//&#10;// int aggregate(const int *a, int n, int (*op)(int, int)) {&#10;//&#10;// }"></textarea>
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
