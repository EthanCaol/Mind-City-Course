---
icon: material/pencil-outline
---

# 作业 21：汉诺塔

有 A、B、C 三根柱子，最初 A 柱上从上到下按从小到大的顺序叠放着 n 个圆盘。现在要把所有圆盘从 A 柱移动到 C 柱，可以借助 B 柱，每次只能移动最上面的一个圆盘，且任何时候都不能把大圆盘放在小圆盘上面。请按顺序输出每一步的移动方案。

### 示例 1

输入：

```text
1
```

输出：

```text
A -> C
```

### 示例 2

输入：

```text
2
```

输出：

```text
A -> B
A -> C
B -> C
```

### 提示

- 输入一行一个整数 n，范围是 1 到 10
- 输出多行，每行格式为 `X -> Y`（`->` 两侧各有一个空格），表示把最上面的圆盘从 X 柱移到 Y 柱
- 可以定义递归函数 `void hanoi(int n, char from, char aux, char to)`，表示把 n 个圆盘从 `from` 柱借助 `aux` 柱移到 `to` 柱
- 递归出口：当 `n == 1` 时，直接输出 `from -> to` 并返回
- 递归步骤：先调用 `hanoi(n - 1, from, to, aux)` 把上面的 n-1 个圆盘移到辅助柱，再输出 `from -> to` 移动最下面的圆盘，最后调用 `hanoi(n - 1, aux, from, to)` 把那 n-1 个圆盘移到目标柱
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
