---
icon: material/pencil-outline
---

# 作业 25：原地移除元素

实现一个函数，在不使用额外数组的情况下，原地删除整数数组中所有等于指定值 `val` 的元素，保持其余元素的相对顺序不变，并返回删除后的新长度。

### 函数接口

```c
int remove_element(int *a, int n, int val);
```

其中 `a` 为数组首元素地址，`n` 为原数组长度（0 <= n <= 100000），`val` 为需要删除的值。函数返回新长度 `k`，并保证 `a[0]` 到 `a[k - 1]` 中存放的是保留下来的元素。

### 示例 1

输入：

```text
6 3
3 2 2 3 4 3
```

输出：

```text
3
2 2 4
```

### 示例 2

输入：

```text
4 5
5 5 5 5
```

输出：

```text
0
```

### 提示

- 本题为函数题，只需提交 `remove_element` 函数的实现，不要定义 `main` 函数
- 建议使用快慢双指针 `int *slow = a, *fast = a` 遍历数组，遇到 `*fast != val` 时写入 `*slow` 并移动 `slow`，最后返回 `(int)(slow - a)`
- 注意 `n = 0` 或所有元素都被删除（返回 `0`）的边界情况
- 除结果外不用输出其他内容


## 提交和评测

!!! note "先自测，再提交"
    - 使用 IDE 写好代码，先在本机运行一遍样例
    - 所有样例通过后，再把代码粘贴到这里进行提交
    - 助教服务器的性能有限，建议先自测再提交
    - 2 分钟最多交 5 次，如果提交太频繁会被拒绝，稍后再提交即可

<div class="judge" id="judge" data-homework="作业25">
  <div class="judge__bar">
    <label class="judge__label" for="judge-id">你的学号：</label>
    <input id="judge-id" class="judge__id" type="text" inputmode="numeric" autocomplete="off" maxlength="11" placeholder="11位学号">
    <button id="judge-submit" type="button">提交</button>
  </div>

  <div class="judge__editor">
    <pre class="judge__gutter" id="judge-gutter" aria-hidden="true"></pre>
    <pre class="judge__highlight" id="judge-highlight" aria-hidden="true"></pre>
    <textarea id="judge-code" class="judge__code" spellcheck="false" placeholder="// 不需要写 main 函数&#10;// 默认也不用写头文件&#10;// 只需实现下面这个函数&#10;//&#10;// int remove_element(int *a, int n, int val) {&#10;//&#10;// }"></textarea>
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
