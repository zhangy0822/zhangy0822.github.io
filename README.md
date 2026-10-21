# Yan Zhang — Academic Website

Personal academic website: https://zhangy0822.github.io

## 日常更新

- `_pages/about.md`：个人介绍、近期动态、精选论文和项目奖励。
- `_data/publications.json`：论文信息。首页精选论文、论文列表和 CV 共用这一份数据。
- `_pages/cv.md`：任职、教育、项目、荣誉与学术服务。
- `_config.yml`：邮箱、单位与社交主页。
- `assets/css/academic.css`：页面样式。

论文只收录已录用或正式发表的工作；第一作者、通讯作者和共同通讯作者按本人确认的信息标注。`selected: true` 表示在首页展示。新增论文时保持按年份从新到旧排列，未正式发表的已录用论文应在 `venue` 中注明 Accepted。

## 本地预览与发布

### 这台 Mac 上的双击预览

1. 修改源码并保存。
2. 在网站文件夹里双击 `生成网站预览.command`。
3. 等待提示“预览已更新”，浏览器会打开 `local/preview/index.html`；可以点击 About、Publications、CV 检查三个页面。
4. 每次再修改源码后，重新双击一次。仅刷新旧页面不会重新生成；如果浏览器仍显示旧内容，生成完成后按 ⌘R 刷新。

这个工具只生成本地静态副本，不会执行 Git 提交、上传或发布。预览结果可以直接双击打开，不需要一直运行服务器。请修改源码，勿直接修改生成的 HTML。

本机依赖已保存在 `local/preview-runtime`，请保留这个目录；它和预览结果都被 Git 忽略，不会随仓库上传。这个环境适用于当前 Mac，换电脑后需要重新配置。生成失败时会保留已有预览，详细信息在 `local/preview-build.log`。

也可以在网站目录中运行：

```sh
./生成网站预览.command
```

### 常规 Jekyll 预览与发布

项目沿用 Jekyll / GitHub Pages。安装受支持版本的 Ruby 和 Bundler 后，在本目录运行：

```sh
bundle install
bundle exec jekyll serve
```

打开终端显示的本地网址预览。确认内容后，可在 GitHub Desktop 中检查 Changes，填写说明，Commit to master，再点击 Push origin。网站是否更新以仓库的 GitHub Pages 构建结果为准。

本次整理未执行 commit、push 或网站发布。原始 Word 简历和私人联系方式未加入仓库。

## 内容说明

论文题目、作者顺序和链接根据作者的 Google Scholar 主页核对；作者身份由本人确认。HiCer 按正式卷期记为 2025 年，iEBAKER 按正式卷期记为 2026 年（2025 年录用）。未录用的 arXiv 预印本未收录。TAP-RAG 已由本人确认于 2026 年 8 月录用至 Findings of EMNLP，作为共同通讯作者论文收录。News 使用本人确认的录用或获奖月份，与期刊卷期年份区分；首页保持 6 篇第一作者或通讯作者代表作。

未使用的原模板示例内容保留在源码中，但已从网站构建中排除。网站基于 [Academic Pages](https://github.com/academicpages/academicpages.github.io) 与 Jekyll，保留原模板许可证。
