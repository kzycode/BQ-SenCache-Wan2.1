# GitHub 建仓与上传步骤

## 方案 A：网页创建仓库 + 服务器命令上传

1. 打开 GitHub，点击右上角 `+` → `New repository`。
2. Repository name 建议：`BQ-SenCache-Wan2.1`。
3. 选择 Public 或 Private。
4. 不要勾选自动生成 README，避免和本地 README 冲突。
5. 点击 Create repository。

然后在服务器执行：

```bash
cd ~/autodl-tmp/heikesong/BQ-SenCache-Wan2.1

git init
git add .
git commit -m "initial submission for BQ-SenCache Wan2.1"
git branch -M main
git remote add origin https://github.com/YOUR_NAME/BQ-SenCache-Wan2.1.git
git push -u origin main
```

如果服务器没有登录 GitHub，建议用 Personal Access Token，或者先把 zip 下载到本地，在本地上传。

## 方案 B：先打包，下载到本地后上传

```bash
cd ~/autodl-tmp/heikesong
zip -r BQ-SenCache-Wan2.1.zip BQ-SenCache-Wan2.1
```

下载 zip 后，在本地解压并用 GitHub Desktop 或网页上传。
