# pairwise-csv-bulk-import

## 领域

应用开发

## 主题

CSV 批量导入用户

## 说明

重复按唯一键、批次按事务、取消按中止。

## 目录

- `fullstack/__init__.py`
- `fullstack/csvimport.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_csvimport.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
