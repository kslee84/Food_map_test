import streamlit as st
import pandas as pd

# 1. 데이터 불러오기
@st.cache_data
def load_data():
    df_main = pd.read_excel('fla_vegetable.xlsx')
    df_analysis = pd.read_excel('ingredient_family_analysis.xlsx')
    return df_main, df_analysis

df_main, df_analysis = load_data()

# 2. 웹사이트 화면 디자인
st.title("🥬 AI 농식품-성분-효능 대시보드")
st.sidebar.header("🔍 채소 검색")

# 채소 목록(첫 번째 열) 가져오기
vegetable_list = df_main.iloc[:, 0].dropna().unique().tolist()
selected_veg = st.sidebar.selectbox("알고 싶은 채소를 선택하세요:", vegetable_list)

# 3. 데이터 매핑 및 출력
if selected_veg:
    st.subheader(f"🌱 '{selected_veg}' 분석 결과")
    
    # 선택한 채소의 데이터 찾기
    veg_data = df_main[df_main.iloc[:, 0] == selected_veg].iloc[0]
    
    # 성분이 존재하는 것만 필터링 (기호 '-' 제외)
    ingredients = []
    for col in df_main.columns[1:]:
        val = veg_data[col]
        if pd.notna(val) and val != '-':
            try:
                if float(val) > 0:
                    ingredients.append(col)
            except:
                pass
                
    if len(ingredients) == 0:
        st.warning("이 채소에서 검출된 플라보노이드 데이터가 없습니다.")
    else:
        st.success(f"총 {len(ingredients)}개의 플라보노이드 성분이 발견되었습니다!")
        
        st.write("### 💡 성분별 주요 효능 및 논문 출처")
        for ing in ingredients:
            match = df_analysis[df_analysis['IngredientName'] == ing]
            if not match.empty:
                info = match['FamilyAnalysis'].values[0]
                st.info(f"**성분명: {ing}**\n\n{info}")
