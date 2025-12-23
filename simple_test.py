import streamlit as st
import sys, os

st.title('环境测试')

# 显示环境信息
st.subheader('Python环境')
st.write(f'Python 解释器路径: {sys.executable}')
st.write(f'Python 版本: {sys.version}')
st.write(f'当前工作目录: {os.getcwd()}')

# 检查openpyxl
st.subheader('依赖检查')
try:
    import openpyxl
    st.success(f'✅ openpyxl 已安装: 版本 {openpyxl.__version__}')
    st.write(f'路径: {openpyxl.__file__}')
except ImportError as e:
    st.error(f'❌ openpyxl 未安装: {e}')

# 检查Excel文件
st.subheader('文件检查')
if os.path.exists('两版合并后的年报数据_完整版.xlsx'):
    st.success('✅ Excel文件存在')
    
    # 尝试读取Excel文件
    try:
        import pandas as pd
        df = pd.read_excel('两版合并后的年报数据_完整版.xlsx', engine='openpyxl')
        st.success(f'✅ 成功读取Excel文件')
        st.write(f'数据行数: {len(df)}')
        st.write(f'数据列数: {len(df.columns)}')
        st.write(f'前5行数据:')
        st.dataframe(df.head())
    except Exception as e:
        st.error(f'❌ 读取Excel文件失败: {e}')
else:
    st.error('❌ Excel文件不存在')
    files = os.listdir('.')
    st.write(f'当前目录下的文件: {files}')
