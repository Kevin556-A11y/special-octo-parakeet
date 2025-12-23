# 上市公司数字化转型指数查询系统使用说明

## 环境问题解决方案总结

### 已解决的问题
- ✅ 成功解决了"数据加载失败：缺少必要的依赖包 'openpyxl'"的错误
- ✅ 确认了Python环境一致性：`C:\Python3\python.exe` 中已正确安装 `openpyxl 3.1.5`
- ✅ 主应用已通过绝对Python路径成功启动

### 运行方法

#### 方法1：使用绝对Python路径（推荐）
```powershell
C:\Python3\python.exe -m streamlit run digitization_index_app.py --server.port 8503
```

#### 方法2：使用批处理文件
```powershell
# 先确保批处理文件包含正确的Python路径
.un_app.bat
```

### 环境检查

应用已集成环境检查功能，可通过左侧边栏的"🖥️ 环境信息"查看：
- Python解释器路径
- Python版本
- 当前工作目录
- openpyxl安装状态
- 一键安装openpyxl功能

### 依赖验证结果

```
Python解释器路径: C:\Python3\python.exe
Python版本: 3.10.11
openpyxl版本: 3.1.5
Excel文件读取能力: ✅ 正常
```

## 应用功能

### 核心功能
- 支持股票代码下拉选择或手动输入查询
- 可选择不同年份查看历史数据
- 展示详细的数字化转型指标（人工智能、大数据、云计算、区块链等）
- 提供历年数字化转型指数趋势图
- 支持模糊匹配股票代码

### 数据说明
- 数据源：`两版合并后的年报数据_完整版.xlsx`
- 数据覆盖范围：多个上市公司的历年数字化转型指数
- 指数计算：基于年报文本分析的数字化相关词汇词频统计

## 常见问题与解决方法

### 1. 依赖问题
**问题**：提示"缺少必要的依赖包 'openpyxl'"
**解决**：
- 使用绝对Python路径安装：`C:\Python3\python.exe -m pip install openpyxl`
- 或通过应用侧边栏的"🔧 自动安装openpyxl"按钮安装

### 2. 环境一致性问题
**问题**：pip显示已安装但应用无法使用
**解决**：
- 确保Streamlit与pip使用相同的Python环境
- 始终使用绝对路径运行：`C:\Python3\python.exe -m streamlit run ...`

### 3. 文件问题
**问题**：提示"未找到Excel文件"
**解决**：
- 确保`两版合并后的年报数据_完整版.xlsx`文件在应用同一目录下
- 检查文件名是否完全匹配（区分大小写）

## 技术细节

### 环境要求
- Python版本：3.10.11+
- 依赖包：
  - streamlit
  - pandas
  - openpyxl

### 关键技术点
- 使用`@st.cache_data`优化数据加载性能
- 显式指定Excel读取引擎：`pd.read_excel(..., engine='openpyxl')`
- 环境检测与自动修复机制
- 响应式布局设计

## 更新日志

### 2025-12-23
- 修复了openpyxl依赖问题
- 增加了环境检查功能
- 优化了数据加载逻辑
- 增加了详细的错误提示和解决方案指导

---

**© 2025 上市公司数字化转型指数分析系统**
