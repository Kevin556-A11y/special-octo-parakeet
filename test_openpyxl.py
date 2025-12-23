import sys, os
print(f"Python解释器路径: {sys.executable}")
print(f"Python版本: {sys.version}")
print(f"当前工作目录: {os.getcwd()}")
print(f"sys.path: {sys.path}")

try:
    import openpyxl
    print(f"✅ openpyxl已安装: 版本 {openpyxl.__version__}")
    print(f"openpyxl路径: {openpyxl.__file__}")
except ImportError as e:
    print(f"❌ openpyxl未安装或无法导入: {e}")
    
    # 检查pip列表
    try:
        import subprocess
        pip_list = subprocess.check_output([sys.executable, '-m', 'pip', 'list'], universal_newlines=True)
        if 'openpyxl' in pip_list:
            print(f"⚠️ openpyxl在pip列表中但无法导入")
        else:
            print(f"⚠️ openpyxl不在pip列表中")
    except Exception as pip_e:
        print(f"检查pip列表出错: {pip_e}")

try:
    import pandas as pd
    print(f"pandas版本: {pd.__version__}")
    # 测试Excel读取
    try:
        print("测试Excel文件读取...")
        # 检查文件是否存在
        if os.path.exists('两版合并后的年报数据_完整版.xlsx'):
            print("✅ Excel文件存在")
            # 尝试使用openpyxl引擎读取
            df = pd.read_excel('两版合并后的年报数据_完整版.xlsx', engine='openpyxl', nrows=5)
            print("✅ 成功读取Excel文件示例数据")
            print(f"数据示例: {df.head()}")
        else:
            print("❌ Excel文件不存在")
    except Exception as excel_e:
        print(f"❌ Excel读取错误: {excel_e}")
except ImportError as pandas_e:
    print(f"❌ pandas未安装: {pandas_e}")