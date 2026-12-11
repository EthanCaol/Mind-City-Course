---
icon: material/pencil-outline
---

# 作业 26：合并有序数组

实现一个函数，将两个非降序排列的整数数组 `a` 和 `b` 合并为一个非降序数组，存入结果数组 `c` 中。

### 函数接口

```c
void merge_arrays(const int *a, int n, const int *b, int m, int *c);
```

其中 `a` 和 `b` 分别为两个有序数组的首地址，`n` 和 `m` 分别为它们的长度（0 <= n, m <= 50000，且 n + m >= 1），`c` 为存放合并结果的数组首地址（已保证空间足够）。

### 示例 1

输入：

```text
3 4
1 3 5
2 3 6 8
```

输出：

```text
1 2 3 3 5 6 8
```

### 示例 2

输入：

```text
0 3
10 20 30
```

输出：

```text
10 20 30
```

### 提示

- 本题为函数题，只需提交 `merge_arrays` 函数的实现，不要定义 `main` 函数
- 可以分别用指针 `pa = a`、`pb = b`、`pc = c` 指向三个数组的当前位置，每次取 `*pa` 和 `*pb` 中较小的一个写入 `*pc`，其中一个数组走完后把另一个数组的剩余元素依次复制到 `c` 末尾
- 注意 `n = 0` 或 `m = 0` 的空数组情况
- 除结果外不用输出其他内容


## 提交和评测

!!! note "先自测，再提交"
    - 使用 IDE 写好代码，先在本机运行一遍样例
    - 所有样例通过后，再把代码粘贴到这里进行提交
    - 助教服务器的性能有限，建议先自测再提交
    - 2 分钟最多交 5 次，如果提交太频繁会被拒绝，稍后再提交即可

<div class="judge" id="judge" data-homework="作业26">
  <div class="judge__bar">
    <label class="judge__label" for="judge-id">你的学号：</label>
    <input id="judge-id" class="judge__id" type="text" inputmode="numeric" autocomplete="off" maxlength="11" placeholder="11位学号">
    <button id="judge-submit" type="button">提交</button>
  </div>

  <div class="judge__editor">
    <pre class="judge__gutter" id="judge-gutter" aria-hidden="true"></pre>
    <pre class="judge__highlight" id="judge-highlight" aria-hidden="true"></pre>
    <textarea id="judge-code" class="judge__code" spellcheck="false" placeholder="// 不需要写 main 函数&#10;// 默认也不用写头文件&#10;// 只需实现下面这个函数&#10;//&#10;// void merge_arrays(const int *a, int n, const int *b, int m, int *c) {&#10;//&#10;// }"></textarea>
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
