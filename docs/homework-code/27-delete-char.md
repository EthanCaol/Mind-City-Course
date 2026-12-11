---
icon: material/pencil-outline
---

# 作业 27：删除指定字符

实现一个函数，使用字符指针原地删除字符串 `s` 中所有等于指定字符 `c` 的字符。

### 函数接口

```c
void del_char(char *s, char c);
```

其中 `s` 为以 `'\0'` 结尾的字符串首地址（长度不超过 1000），`c` 为要删除的字符。

### 示例 1

输入：

```text
hello_world l
```

输出：

```text
heo_word
```

### 示例 2

输入：

```text
banana a
```

输出：

```text
bnn
```

### 提示

- 本题为函数题，只需提交 `del_char` 函数的实现，不要定义 `main` 函数
- 可以用两个字符指针 `char *p = s, *q = s` 遍历字符串：当 `*p != c` 时把 `*p` 写入 `*q` 并后移 `q`，循环结束后别忘了补上 `*q = '\0'`
- 注意所有字符都被删空或字符串中不存在 `c` 的情况
- 除结果外不用输出其他内容


## 提交和评测

!!! note "先自测，再提交"
    - 使用 IDE 写好代码，先在本机运行一遍样例
    - 所有样例通过后，再把代码粘贴到这里进行提交
    - 助教服务器的性能有限，建议先自测再提交
    - 2 分钟最多交 5 次，如果提交太频繁会被拒绝，稍后再提交即可

<div class="judge" id="judge" data-homework="作业27">
  <div class="judge__bar">
    <label class="judge__label" for="judge-id">你的学号：</label>
    <input id="judge-id" class="judge__id" type="text" inputmode="numeric" autocomplete="off" maxlength="11" placeholder="11位学号">
    <button id="judge-submit" type="button">提交</button>
  </div>

  <div class="judge__editor">
    <pre class="judge__gutter" id="judge-gutter" aria-hidden="true"></pre>
    <pre class="judge__highlight" id="judge-highlight" aria-hidden="true"></pre>
    <textarea id="judge-code" class="judge__code" spellcheck="false" placeholder="// 不需要写 main 函数&#10;// 默认也不用写头文件&#10;// 只需实现下面这个函数&#10;//&#10;// void del_char(char *s, char c) {&#10;//&#10;// }"></textarea>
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
