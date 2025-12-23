import streamlit as st
import pandas as pd
import sys, os

# 添加环境检查
st.sidebar.header('🖥️ 环境信息')
with st.sidebar.expander('查看详细信息', expanded=False):
    st.write(f'Python 解释器路径: {sys.executable}')
    st.write(f'Python 版本: {sys.version}')
    st.write(f'当前工作目录: {os.getcwd()}')
    
    # 检查openpyxl
    try:
        import openpyxl
        st.success(f'✅ openpyxl: 版本 {openpyxl.__version__}')
    except ImportError:
        st.error('❌ openpyxl: 未安装')
        
        # 检查pip列表
        st.info('正在检查已安装的包...')
        import subprocess
        try:
            pip_list = subprocess.check_output([sys.executable, '-m', 'pip', 'list'], universal_newlines=True)
            if 'openpyxl' in pip_list:
                st.warning('⚠️ openpyxl 已安装但无法导入！这可能是环境问题。')
            else:
                st.warning('⚠️ openpyxl 未在当前Python环境中安装。')
                
            # 显示当前Python环境的site-packages路径
            import site
            st.write(f'site-packages 路径: {site.getsitepackages()}')
            
            # 尝试安装openpyxl
            if st.button('🔧 自动安装openpyxl', key='install_openpyxl'):
                try:
                    subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'openpyxl'])
                    st.success('✅ openpyxl 安装成功！请刷新页面。')
                except Exception as e:
                    st.error(f'❌ 安装失败: {e}')
        except Exception as e:
            st.error(f'检查包时出错: {e}')

# 设置页面配置
st.set_page_config(
    page_title='上市公司数字化转型指数查询系统',
    page_icon='📊',
    layout='wide',
    initial_sidebar_state='expanded'
)

# 设置页面标题
st.title('📊 上市公司数字化转型指数查询系统')

# 添加应用说明
st.markdown("""
该应用用于查询上市公司的数字化转型指数，基于年报文本分析得出的数字化相关指标。

**功能特点：**
- 支持股票代码下拉选择或手动输入查询
- 可选择不同年份查看历史数据
- 展示详细的数字化转型指标（人工智能、大数据、云计算、区块链等）
- 提供历年数字化转型指数趋势图
- 支持模糊匹配股票代码

**使用方法：**
1. 在左侧边栏选择或输入股票代码
2. 选择要查询的年份
3. 查看右侧的查询结果和详细指标
""")

# 添加分隔线
st.divider()

# 添加数据缓存装饰器，提升性能
@st.cache_data(ttl=3600, show_spinner='正在加载数据...')
def load_data():
    # 先检查openpyxl是否可用
    try:
        import openpyxl
        st.session_state['openpyxl_available'] = True
    except ImportError:
        st.session_state['openpyxl_available'] = False
    
    # 显式指定openpyxl引擎以确保Excel文件正确读取
    df = pd.read_excel('两版合并后的年报数据_完整版.xlsx', engine='openpyxl')
    # 提前将股票代码转换为字符串类型并确保6位格式（补前导零），减少重复转换
    df['股票代码'] = df['股票代码'].astype(str).str.zfill(6)
    return df

# 读取Excel数据
try:
    df = load_data()
    # 显示数据加载成功的统计信息
    with st.expander('📊 数据加载详情', expanded=False):
        st.write(f'**总企业数量:** {len(df["股票代码"].unique())}')
        st.write(f'**年份范围:** {min(df["年份"].unique())} - {max(df["年份"].unique())}')
        st.write(f'**总记录数:** {len(df)}')
    st.success('✅ 数据加载成功！')
except FileNotFoundError:
    st.error('❌ 错误：未找到"两版合并后的年报数据_完整版.xlsx"文件，请确保文件在当前目录下。')
    st.info('💡 提示：请检查文件名是否正确，或重新上传数据文件。')
    st.stop()
except PermissionError:
    st.error('❌ 权限错误：无法读取数据文件，请检查文件权限。')
    st.stop()
except ImportError as e:
    if 'openpyxl' in str(e):
        st.error('❌ 数据加载失败：缺少必要的依赖包 "openpyxl"')
        st.info('💡 解决方案：')
        st.code('pip install openpyxl', language='bash')
        st.markdown('''
        **如果仍然无法解决：**
        1. 检查是否使用了虚拟环境
        2. 确保Streamlit使用的Python环境与安装openpyxl的环境一致
        3. 尝试使用绝对路径安装：`C:\Python3\Scripts\pip install openpyxl`
        ''')
    else:
        st.error(f'❌ 导入错误：{str(e)}')
    st.stop()
except Exception as e:
    st.error(f'❌ 数据加载失败：{str(e)}')
    st.info('💡 提示：可能是文件格式错误或数据结构不符合预期，请检查Excel文件内容。')
    st.stop()

# 获取所有股票代码列表（去重）
stock_codes = sorted(df['股票代码'].unique())

# 创建侧边栏
st.sidebar.header('🔍 查询参数')

# 添加侧边栏帮助信息
with st.sidebar.expander('💡 使用帮助'):
    st.markdown("""
    **股票代码查询方式：**
    1. 从下拉列表中直接选择
    2. 手动输入进行模糊匹配
    
    **示例：**
    - 输入"600000"可精确匹配浦发银行
    - 输入"600"可匹配所有以"600"开头的股票
    
    **年份选择：**
    选择要查询的具体年份，系统会显示该年份的数字化转型指数
    """)

# 股票代码输入方式1：下拉选择
selected_code = st.sidebar.selectbox(
    '选择股票代码',
    stock_codes,
    help='从列表中选择要查询的股票代码'
)

# 股票代码输入方式2：手动输入（支持模糊匹配，自动补前导零）
manual_code = st.sidebar.text_input(
    '或手动输入股票代码',
    help='支持模糊匹配，例如输入"60000"可匹配所有以"60000"开头的股票，系统会自动补前导零'
)

# 年份选择
available_years = sorted(df['年份'].unique())
selected_year = st.sidebar.selectbox(
    '选择年份',
    available_years,
    help='选择要查询的年份'
)

# 确定最终使用的股票代码
if manual_code:
    # 自动补前导零并确保6位格式
    normalized_code = manual_code.strip().zfill(6)
    # 模糊匹配股票代码（同时匹配原始输入和补零后的代码）
    matching_codes = [code for code in stock_codes if manual_code in code or normalized_code in code]
    
    if matching_codes:
        # 按匹配度排序（优先完全匹配，然后按代码排序）
        matching_codes.sort(key=lambda x: (x != normalized_code, x))
        
        if len(matching_codes) == 1:
            final_code = matching_codes[0]
            st.sidebar.success(f'✅ 匹配到股票代码: {final_code}')
        else:
            st.sidebar.info(f'🔍 找到{len(matching_codes)}个匹配结果，请选择：')
            final_code = st.sidebar.selectbox(
                '选择匹配的股票代码',
                matching_codes,
                key='matched_codes_select',
                # 默认选择最匹配的代码（补零后的代码如果存在的话）
                index=0 if normalized_code not in matching_codes else matching_codes.index(normalized_code)
            )
    else:
        st.sidebar.error(f'❌ 未找到匹配"{manual_code}"的股票代码')
        st.sidebar.info(f'💡 请确保股票代码格式正确（例如：600000）')
        final_code = None
else:
    final_code = selected_code

# 查询数据
if final_code:
    # 根据股票代码和年份过滤数据
    filtered_df = df[(df['股票代码'] == final_code) & (df['年份'] == selected_year)]
    
    if not filtered_df.empty:
        # 获取查询结果
        result = filtered_df.iloc[0]
        
        # 显示结果
        st.header('查询结果')
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader('企业基本信息')
            st.write(f'**股票代码:** {result["股票代码"]}')
            st.write(f'**企业名称:** {result["企业名称"]}')
            st.write(f'**查询年份:** {result["年份"]}')
        
        with col2:
            st.subheader('数字化转型指数')
            st.metric(label='数字化转型指数', value=f'{result["数字化转型指数"]:.2f}')
        
        # 显示详细数据
        st.subheader('详细数字化指标')
        metrics_df = filtered_df[[
            '人工智能词频数', '大数据词频数', '云计算词频数', '区块链词频数', 
            '数字技术运用词频数', '技术维度', '应用维度', '词总'
        ]].T
        metrics_df.columns = ['数值']
        st.dataframe(metrics_df, use_container_width=True)
        
        # 显示历年数字化转型指数趋势
        st.subheader('历年数字化转型指数趋势')
        company_data = df[df['股票代码'] == final_code]
        if len(company_data) > 1:
            # 按年份排序
            company_data = company_data.sort_values('年份')
            
            # 创建趋势图
            st.line_chart(
                company_data.set_index('年份')['数字化转型指数'],
                use_container_width=True,
                height=300,
                color='#1f77b4'
            )
            
            # 显示趋势数据表格
            trend_data = company_data[['年份', '数字化转型指数']].sort_values('年份', ascending=False)
            st.dataframe(trend_data.set_index('年份'), use_container_width=True)
        else:
            st.info('该企业只有一年的数据，无法展示趋势图')
        
    else:
        st.warning(f'未找到股票代码 {final_code} 在 {selected_year} 年的数据')

# 数据概览
st.header('📈 数据概览')

# 添加详细统计信息
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric('总企业数量', df['股票代码'].nunique())
    st.caption('包含的上市公司总数')

with col2:
    st.metric('年份范围', f'{min(available_years)}-{max(available_years)}')
    st.caption('数据覆盖的时间跨度')

with col3:
    st.metric('数据记录数', len(df))
    st.caption('所有企业-年份的总记录数')

with col4:
    avg_index = df['数字化转型指数'].mean()
    st.metric('平均转型指数', f'{avg_index:.2f}')
    st.caption('所有记录的数字化转型指数平均值')

# 添加数据说明
st.markdown("""
**数据说明：**
- 数字化转型指数基于年报文本中数字化相关词汇的词频分析
- 涵盖人工智能、大数据、云计算、区块链等核心数字技术维度
- 技术维度和应用维度综合计算得出最终指数
- 指数值范围：0-100，值越高表示数字化转型程度越深
""")

# 显示数据样本
if st.checkbox('显示数据样本'):
    st.subheader('数据样本')
    st.dataframe(df.sample(10), use_container_width=True)

# 添加页脚信息
st.divider()
st.markdown("""
**© 2025 上市公司数字化转型指数分析系统**

数据来源：上市公司年报文本分析  
更新时间：2025-12-23  
版本：1.0.0
""", unsafe_allow_html=True)
