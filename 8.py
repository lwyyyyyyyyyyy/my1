import streamlit as st
import pandas as pd
st.set_page_config(page_title='多页面展示', page_icon='🐒')


st.image("D:\streamlit-env\image.png")
tab1,tab2=st.tabs(["数字档案","南宁美食数据"])


with tab1:
    st.title("🐶宠物 大黄-数字档案")
    st.subheader("🗝️基础信息")
    st.text("品种：中华田园犬  别名：土狗、柴犬")
    st.text("年龄|性别：1岁|男")
    st.text("婚姻状态：单身")
    st.subheader("💪身体状况")
    st.text("疫苗✅️     绝育✅️     体型肥胖❌")
    st.subheader("📈技能矩阵")
    c1, c2, c3 = st.columns(3)
    c1.metric(label="熟悉指令", value="96%", delta="优秀")
    c2.metric(label="领地意识强", value="90%", delta="优秀")
    c3.metric(label="警惕性高", value="90%", delta="优秀")
    st.subheader("🐕幼儿园小狗保安",help="打分情况")

    data = {
    '家长反馈':[89, 90, 85, 92, 95],
    '工作状态':[90, 92, 90, 99, 93],
    '老师评价':[92, 95, 89, 92, 94],
    }
    index = pd.Series(['01月', '02月', '03月', '04月', '05月'], name='月份')
    df = pd.DataFrame(data, index=index)

    st.write(df)

with tab2:
    st.header("🍔南宁美食探索")
    st.text("探索广西南宁最受欢迎的美食地点！选择你感兴趣的餐厅类型，查看评分和位置.")

    st.header("用餐高峰时段")
    st.header("💰不同类型餐厅价格")

    data = {
    '餐厅价格':[17, 25, 45, 35],
    
    }
    index = pd.Series(['中餐','快餐','西餐','自助餐'],name='餐厅')
    df=pd.DataFrame(data,index=index)

    st.dataframe(df)

    st.line_chart(df)



    map_data={'latitude':[22.787419,22.843739,22.798225],
          'longitude':[108.387165,108.288224,108.311483]
    }

    st.map(pd.DataFrame(map_data))
    
