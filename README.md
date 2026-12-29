# CI 练习项目

三个你练过的函数（safe_int / pick_failed / make_line）+ pytest 测试 + 一个最小 GitHub Actions 工作流。

## 本地跑测试

```powershell
cd D:\lmy\practice\ci-demo
python -m pytest -q
```

## 让 CI 真正跑起来（需要你自己的 GitHub 账号）

1. 在 GitHub 网页上新建一个仓库，比如叫 `ci-demo`，**Public**（私有仓库 Actions 有额度限制，练习用公开的最省事）。
2. 在这个目录执行：

```powershell
cd D:\lmy\practice\ci-demo
git init
git add .
git commit -m "add calculator with tests and CI"
git branch -M main
git remote add origin https://github.com/你的用户名/ci-demo.git
git push -u origin main
```

3. push 完打开仓库页面的 **Actions** 标签：应该能看到一条 CI 正在跑，几分钟后变绿。
4. 点进去看每个 step 的日志：checkout → setup-python → pip install → pytest。

## 必做：故意弄坏一次

验证 CI 真的会报警，而不是摆设：

1. 打开 `test_calculator.py`，把 `test_safe_int_normal` 里的 `assert safe_int("3") == 3` 改成 `== 4`。
2. commit + push。
3. Actions 里这次必须**变红**，点进去能看到是哪条测试挂的。
4. 改回 `== 3`，再 push，必须**变绿**。

做到这一步，你就完整经历了「搭 CI → 看它绿 → 故意弄坏看它红 → 修好再变绿」，
这就是 CI 的日常使用闭环。

## 注意

- 这个 demo 没有密钥、没有内网地址、没有本地文件依赖，所以能直接在 CI 的 Linux 机器上跑。
- 你自己公司的脚本（run_107_cases.py 那类）**不要原样推 GitHub**：里面有 token 和内网地址。
