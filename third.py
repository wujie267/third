import streamlit as st

st.set_page_config(page_title='CDPROJEKT', page_icon='🖖')  # 修正拼写错误（CDPROJECKT→CDPROJEKT）

# 图片数组（修复语法错误：字典间缺少逗号、字符串未闭合、缩进混乱）
images = [
    {
        'url': 'https://imgo.youxiniao.com/img2020/12/10/10/2020121012512345.jpg',
        'parm': '2077海报'
    },  # 修复：添加逗号分隔字典
    {
        'url': 'https://img3.donews.com/uploads/img3/img_pic_1600503683_14.jpg',
        'parm': '2077实机演示'
    },  # 修复：添加逗号分隔字典
    {
        'url': 'https://img3.donews.com/uploads/img3/img_pic_1600503679_3.jpg',
        'parm': '截图'
    },  # 修复：添加逗号分隔字典
    {
        'url': 'https://n.sinaimg.cn/sinakd20110/762/w1000h562/20220919/97e7-5e7b09c7bf0a44b31d9be80b28921976.jpg',
        'parm': '边缘行者'
    },  # 修复：添加逗号分隔字典
    {
        'url': 'https://n.sinaimg.cn/sinakd20110/0/w1024h576/20220919/6614-526476a761047a876145ff73b8877690.jpg',
        'parm': '2077'  # 修复：添加逗号分隔键值对，闭合字符串
    }
]

# 初始化session_state（修复语法错误：缺少if、拼写错误、括号错误）
if 'ind' not in st.session_state:
    st.session_state['ind'] = 0  # 修复：session_state拼写、引号和括号错误

# 定义上一张和下一张的逻辑（拆分函数，避免混淆）
def next_img():
    # 下一张：索引+1，超过最后一张回到0
    st.session_state['ind'] = (st.session_state['ind'] + 1) % len(images)

def prev_img():
    # 上一张：索引-1，小于0时回到最后一张
    st.session_state['ind'] = (st.session_state['ind'] - 1) % len(images)

# 显示当前图片（修复语法错误：空格错误、减号错误）
st.image(
    images[st.session_state['ind']]['url'],
    caption=images[st.session_state['ind']]['parm']  # 修复：减号→等号
)

# 按钮布局（修复上一张按钮的回调函数）
c1, c2 = st.columns(2)
with c1:
    st.button('上一张', on_click=prev_img, use_container_width=True)  # 修复：绑定prev_img函数
with c2:
    st.button('下一张', on_click=next_img, use_container_width=True)
