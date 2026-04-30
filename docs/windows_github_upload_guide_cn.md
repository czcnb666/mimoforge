# Windows 上传 GitHub 步骤

## 1. 解压项目

把 `mimoforge_full_project.zip` 解压到一个英文路径，例如：

```text
C:\Users\你的用户名\Documents\mimoforge
```

## 2. 本地运行

打开 PowerShell：

```powershell
cd C:\Users\你的用户名\Documents\mimoforge
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python run_demo.py
```

看到 `Demo finished.`、`compile_status: PASS`、`functional_status: PASS` 后，说明项目可以演示。

## 3. 新建 GitHub 仓库

在 GitHub 新建仓库：

```text
Repository name: mimoforge
Visibility: Public
```

不要勾选 “Add a README file”，因为项目里已经有 README。

## 4. 推送到 GitHub

```powershell
git init
git add .
git commit -m "Initial MimoForge MVP"
git branch -M main
git remote add origin https://github.com/你的用户名/mimoforge.git
git push -u origin main
```

## 5. 提交申请时放什么链接

在表单里填写 GitHub 仓库地址，例如：

```text
https://github.com/你的用户名/mimoforge
```

证明材料建议上传：

1. GitHub README 首页截图；
2. PowerShell 运行 `python run_demo.py` 的截图；
3. `outputs/demo_study_timer` 文件树截图；
4. `agent_trace.jsonl` 截图；
5. `token_usage_report.md` 截图。
