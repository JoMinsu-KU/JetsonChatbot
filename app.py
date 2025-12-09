import streamlit as st
from google import genai
from google.genai import types
import os
import config
from config import Config


# 전체 페이지 스크롤 강제 허용
st.markdown("""
<style>
html, body, [data-testid="stAppViewContainer"] {
    height: auto !important;
    overflow-y: auto !important;
}
[data-testid="stAppViewContainer"]::after {
    content: none !important;
}
</style>
""", unsafe_allow_html=True)

# 페이지 설정
st.set_page_config(
    page_title="Jetson Orin Nano Gemini 챗봇",
    page_icon="🤖",
    layout="wide"
)

def initialize_session_state():
    """세션 상태 초기화"""
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    if "api_key" not in st.session_state:
        st.session_state.api_key = ""

def generate_response_stream(prompt, api_key):
    """Google Gen AI SDK를 사용하여 스트리밍 Gemini 응답 생성"""
    
    # 클라이언트 초기화 - 전달받은 API 키 사용
    client = genai.Client(
        api_key=api_key
    )
    
    # 대화 내용 구성
    contents = []
    for msg in st.session_state.messages:
        if msg["content"]:  # Only append if content is not None/Empty
            role = "user" if msg["role"] == "user" else "model"
            contents.append(types.Content(
                role=role,
                parts=[types.Part(text=str(msg["content"]))]
            ))
        
    # 현재 사용자 입력 추가
    contents.append(types.Content(
        role="user",
        parts=[types.Part(text=prompt)]
    ))
    
    # 스트리밍 응답 생성 - generate_content_stream() 사용
    response = client.models.generate_content_stream(  # stream=True 제거하고 메서드명 변경
        model=Config.GEMINI_MODEL,
        contents=contents,
        config=types.GenerateContentConfig(
            system_instruction=config.SYSTEM_INSTRUCTION,
            temperature=0.7,
            max_output_tokens=10000,
            top_p=0.8,
            top_k=40
        )
    )
    
    # 스트리밍 청크 반환
    for chunk in response:
        if chunk.text:
            yield chunk.text

def main():
    initialize_session_state()
    
    st.title("🤖 젯슨 오린 나노 Gemini 챗봇")
    st.markdown("Vertex AI와 Gemini Pro 모델을 사용하는 챗봇입니다.")
     
    # 사이드바 설정
    with st.sidebar:
        # API 키 입력 섹션 (최상단)
        st.subheader("🔑 API 설정")
        
        # Use a form for better UX
        with st.form("api_key_form"):
            api_key_input = st.text_input(
                "Google API Key",
                value=st.session_state.api_key,
                type="password",
                placeholder="API 키를 입력하세요"
            )
            submitted = st.form_submit_button("💾 저장", use_container_width=True)
            
            if submitted:
                if api_key_input:
                    st.session_state.api_key = api_key_input
                    st.success("✅ API 키가 저장되었습니다!")
                else:
                    st.error("❌ API 키를 입력해주세요.")
        
        # Show current status
        if st.session_state.api_key:
            st.caption("🟢 API 키가 설정됨")
        else:
            st.caption("🔴 API 키가 설정되지 않음")
        
        st.divider()
        
        st.header("설정 정보")
        # API 키 확인 - 사용자 입력 우선, .env 파일 폴백
        current_api_key = st.session_state.api_key or os.getenv("GOOGLE_API_KEY")
        
        if current_api_key:
            st.success("✅ API 키가 설정되었습니다.")
            st.info(f"모델: {Config.GEMINI_MODEL}")
        else:
            st.warning("⚠️ API 키가 설정되지 않았습니다.")
            st.markdown("""
            API 키를 입력하거나 `.env` 파일에 `GOOGLE_API_KEY`를 설정해주세요.
            """)
        
        st.divider()
            
        if st.button("대화 내용 지우기"):
            st.session_state.messages = []
            st.rerun()

    # API 키 확인 - 사용자 입력 우선, .env 파일 폴백
    api_key = st.session_state.api_key or os.getenv("GOOGLE_API_KEY")
    
    if not api_key:
        st.warning("⚠️ API 키를 입력하거나 .env 파일에 GOOGLE_API_KEY를 설정해주세요.")
        st.stop()

    # 채팅 메시지 표시
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # 사용자 입력 처리
    if prompt := st.chat_input("메시지를 입력하세요..."):
        # 사용자 메시지 표시
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # 메시지 히스토리에 추가
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # 스트리밍 응답 생성 및 표시
        with st.chat_message("model"):
            message_placeholder = st.empty()
            message_placeholder.markdown("🤔 생각 중...")  # Show thinking message first
            
            full_response = ""
            first_chunk_received = False
            
            try:
                # 스트리밍으로 응답 받기
                for chunk in generate_response_stream(prompt, api_key):
                    if not first_chunk_received:
                        first_chunk_received = True
                    full_response += chunk
                    # 커서 효과와 함께 실시간 업데이트
                    message_placeholder.markdown(full_response + "▌")
                
                # 최종 응답 표시 (커서 제거)
                if full_response:
                    message_placeholder.markdown(full_response)
                else:
                    full_response = "응답을 생성할 수 없습니다."
                    message_placeholder.markdown(full_response)
                
                # 응답 히스토리에 추가
                st.session_state.messages.append({"role": "model", "content": full_response})
                
            except Exception as e:
                error_message = f"오류가 발생했습니다: {str(e)}"
                message_placeholder.error(error_message)
                # 오류 발생 시에도 히스토리에 기록
                st.session_state.messages.append({"role": "model", "content": error_message})

if __name__ == "__main__":
    main()