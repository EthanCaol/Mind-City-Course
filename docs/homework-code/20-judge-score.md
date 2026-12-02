---
icon: material/pencil-outline
---

# 作业 20：比赛评委打分

一场比赛有 n 名选手参加、m 个评委打分。每名选手的最终得分是去掉一个最高分和一个最低分后，其余 m-2 个分数的平均分。读入所有选手的打分，输出最高得分。

### 示例 1

输入：

```text
3 5
9 8 10 7 9
6 7 8 7 7
10 10 9 9 8
```

输出：

```text
9.33
```

解析：第 1 名选手去掉 10 和 7 后平均分为 `(9+8+9)/3 ≈ 8.67`；第 2 名去掉 8 和 6 后平均分为 `7.00`；第 3 名去掉一个 10 和一个 8 后平均分为 `(10+9+9)/3 ≈ 9.33`。最高得分是 `9.33`。

### 示例 2

输入：

```text
1 4
10 10 10 9
```

输出：

```text
10.00
```

### 提示

- 第一行两个整数 n 和 m，用空格分隔，n 的范围是 1 到 100，m 的范围是 3 到 20
- 接下来 n 行，每行 m 个整数，用空格分隔，表示一名选手的各个打分，每个分数在 0 到 100 之间
- 输出一行，最高得分保留两位小数，行末换行
- 可以定义一个函数 `double calc_score(int a[], int m)`，计算并返回一位选手的最终得分
- 在函数里遍历 m 个分数，同时累计总和、找出最大值和最小值，最后返回 `(sum - max - min) / (double)(m - 2)`；有多个相同的最高分或最低分时，这种做法只去掉其中一个
- 平均分要用浮点除法计算，整数相除会丢掉小数部分
- 除结果外不用输出其他内容


## 提交和评测

!!! note "先自测，再提交"
    - 使用 IDE 写好代码，先在本机运行一遍样例
    - 所有样例通过后，再把代码粘贴到这里进行提交
    - 助教服务器的性能有限，建议先自测再提交
    - 2 分钟最多交 5 次，如果提交太频繁会被拒绝，稍后再提交即可

<div class="judge" id="judge" data-homework="作业20">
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
