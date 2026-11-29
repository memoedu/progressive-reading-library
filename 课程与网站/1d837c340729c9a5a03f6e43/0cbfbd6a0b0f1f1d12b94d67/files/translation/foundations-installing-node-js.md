# Installing Node.js

[原课页](https://www.theodinproject.com/lessons/foundations-installing-node-js)

### [Introduction](https://www.theodinproject.com/lessons/foundations-installing-node-js#introduction)

Node.js（或简称“Node”）是一个 JavaScript runtime environment，让你能够在你的 web browser 之外 run JavaScript。接下来的课程中，有些练习会需要它。在开始之前，我们需要先准备一些必需的 tools，才能在你的 system 上 install Node。

我们将使用 nvm (Node Version Manager) 来 install 它，因为这样可以轻松地 change Node versions 和 upgrade Node。还有一个叫作 npm 的 tool，我们稍后会使用它来 install JavaScript environments 中使用的各种 libraries 和 tools。这两者很容易混淆，所以请仔细阅读！

使用 nvm 来 install Node 也非常容易，所以这应该很快就能完成 :)

### [Lesson overview](https://www.theodinproject.com/lessons/foundations-installing-node-js#lesson-overview)

本节包含你将在本课中学习的主题的总体 overview。

*   Install 并 configure nvm (Node Version Manager)、Node 和 npm。
*   Run 这个 Node REPL。

### [Assignment](https://www.theodinproject.com/lessons/foundations-installing-node-js#assignment)

#### [Installing nvm](https://www.theodinproject.com/lessons/foundations-installing-node-js#installing-nvm)

1.  我们首先需要 install nvm，这样就能轻松地 install 和 manage 我们的 Node installations。请按照你正在使用的 OS 所对应的指南操作：
    *   [Linux](https://github.com/TheOdinProject/curriculum/tree/main/foundations/javascript_basics/installation_guides/linux.md "Linux nvm installation")
    *   [macOS](https://github.com/TheOdinProject/curriculum/tree/main/foundations/javascript_basics/installation_guides/macos.md "macOS nvm installation")

#### [Installing Node](https://www.theodinproject.com/lessons/foundations-installing-node-js#installing-node)

现在我们的 nvm 已经 installed，就可以使用它来 install Node 了。

1.  在你的 terminal 中，run：
    
    ```bash
    nvm install --lts
    ```
    
    这将 install 处于“long-term support”(LTS) 的 Node 的最新 stable version，你会在 terminal 中看到大量 output。如果一切顺利，你应该会在 lines of output 中的某处看到与下面类似的内容（其中的 Xs replaced with 实际的 numbers）：
    
    ```text
    Downloading and installing Node vXX.xx.x...
    ```
    
    如果没有，就 close 这个 terminal，再 re-open 它并再次 run `nvm install --lts`。现在，当你 run `node -v` 时，应该会看到 `vXX.xx.x` 或类似的内容（其中的 Xs replaced with 实际的 numbers）。
    
    Installing Node 时也会同时 installs npm。请 Run `npm -v`，和上面一样，你应该会看到 `XX.xx.x` 或类似的内容。
    
    如果你看到了那些 messages，就说明你已经成功 installed Node 和 npm 了！
    
2.  最后，我们会 implement 一个在 npm v11.10.0 中 introduced 的 setting，它会 delays 新近 released 的 dependencies 的 installation。在你的 terminal 中 Run 以下 command：
    
    ```bash
    npm config set min-release-age=3
    ```
    
    这个 setting 会 prevent npm from installing 那些 released 还不到三天的 dependencies，这可以帮助 avoid 新近 released、可能已 compromised 的 packages 的 issues，并帮助 protect 我们免受 supply chain attacks。
    

#### [Using 这个 Node REPL](https://www.theodinproject.com/lessons/foundations-installing-node-js#using-the-node-repl)

为了方便，Node provides 一个 REPL，它是一个 interactive console，让你可以直接在你的 terminal 中 run 和 edit 你的 JavaScript code，类似于你在上一课用过的 browser 中的 console。这对于在无需每次都 opening 这个 browser 的情况下 debug 或 test non-browser-related code 的 small snippets quickly 会很有帮助。

要 run 这个 Node console，请 open up 你的 terminal，然后单独 run `node`，以 open 这个 REPL。Type `.exit` 以 quit 这个 REPL。
