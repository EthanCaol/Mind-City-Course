# WorkBuddy 安装指南

!!! info "开始之前：全程不需要科学上网"

    WorkBuddy 和配套的 VSCode 插件均可在国内网络环境下直接下载、登录和使用，无需配置代理，也不需要另外申请 API Key。

!!! abstract "全程概览"

    1. 安装 WorkBuddy 桌面端
    2. 在 VSCode 中安装 Tencent Cloud CodeBuddy 插件
    3. 选择模型并开启 Auto Run

## 1. 安装 WorkBuddy 桌面端

打开官网下载安装包：

<https://www.workbuddy.cn/>

下载完成后运行安装程序，按提示完成安装并登录账号即可。

## 2. 安装 WorkBuddy 的 VSCode 插件

WorkBuddy 对应的 VSCode 扩展名称为 Tencent Cloud CodeBuddy（发布者为 `Tencent Cloud`，标识符为 `tencent-cloud.coding-copilot`），搜索时不要只搜 WorkBuddy。

### 2.1 安装扩展并选择模型

1. 打开 VSCode，点击左侧边栏的「扩展」图标。
2. 在搜索框中输入 `Tencent Cloud CodeBuddy`，确认发布者为 `Tencent Cloud` 后点击安装。
3. 安装完成后，打开右侧边栏的 `CODEBUDDY` 面板并登录账号。
4. 点击输入框下方的模型下拉菜单，在 `Built-In Models` 中选择 `Deepseek-V4.1-Flash`。

![在 VSCode 扩展面板安装 Tencent Cloud CodeBuddy 并选择模型](https://image-1379176255.cos.ap-shanghai.myqcloud.com/20261202083745345.png)

!!! warning "使用 WSL 时：两侧都要装"

    如果使用 WSL 远程连接，需要在本地侧和 WSL 侧各装一份。在扩展面板里点击 `Install in WSL: Ubuntu` 按钮即可。

### 2.2 开启 Auto Run

1. 点击 `CODEBUDDY` 面板右上角的齿轮图标进入设置。
2. 切换到 `General` 标签页。
3. 打开第一项 `Auto Run` 开关，使助手在执行命令时自动运行，无需每次手动确认。

![在 CodeBuddy 设置的 General 页开启 Auto Run](https://image-1379176255.cos.ap-shanghai.myqcloud.com/20261202083830396.png)

---

!!! todo "文档完成登记：完成本文全部流程后告知助教"

    <div class="read" id="read" data-page="workbuddy">
      <div class="read__bar">
        <input id="read-id" class="read__input" type="text" inputmode="numeric" autocomplete="off" maxlength="11" placeholder="在这里输入你的学号">
        <button id="read-submit" type="button">我已读完</button>
      </div>
      <p class="read__note" id="read-note" hidden></p>
    </div>
