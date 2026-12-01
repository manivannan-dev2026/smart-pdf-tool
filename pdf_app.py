import streamlit as st
from pypdf import PdfReader, PdfWriter
import io

st.set_page_config(page_title="Help Tech | Smart PDF Tool", page_icon="📄", layout="centered")

st.title("📄 Help Tech — Smart PDF Tool")
st.caption("PDF அளவைக் குறைக்கவும் (Compress) & பல PDF-களை ஒன்றாக இணைக்கவும் (Merge) எளிய கருவி!")

tab1, tab2 = st.tabs(["📉 PDF சுருக்க (Compress PDF)", "🔗 PDF இணைக்க (Merge PDFs)"])

# --- டேப் 1: PDF சுருக்கும் கருவி ---
with tab1:
    st.subheader("📉 PDF அளவைக் குறைக்கவும்")
    uploaded_pdf = st.file_uploader("உங்கள் PDF ஃபைலைத் தேர்ந்தெடுக்கவும்:", type="pdf", key="comp")
    
    if uploaded_pdf:
        original_kb = round(uploaded_pdf.size / 1024, 2)
        st.info(f"அசல் அளவு (Original Size): **{original_kb} KB**")
        
        if st.button("⚡ இப்போது சுருக்கவும் (Compress Now)", type="primary"):
            reader = PdfReader(uploaded_pdf)
            writer = PdfWriter()
            
            for page in reader.pages:
                page.compress_content_streams()
                writer.add_page(page)
                
            output_stream = io.BytesIO()
            writer.write(output_stream)
            compressed_data = output_stream.getvalue()
            new_kb = round(len(compressed_data) / 1024, 2)
            
            st.success(f"✅ புதிய அளவு (Compressed Size): **{new_kb} KB**")
            st.download_button(
                label="📥 சுருக்கப்பட்ட PDF-ஐ டவுன்லோட் செய் (Download)",
                data=compressed_data,
                file_name=f"HelpTech_Compressed_{uploaded_pdf.name}",
                mime="application/pdf"
            )

# --- டேப் 2: பல PDF-களை இணைக்கும் கருவி ---
with tab2:
    st.subheader("🔗 பல PDF-களை ஒன்றாக இணைக்கவும்")
    multi_pdfs = st.file_uploader("இணைக்க வேண்டிய PDF ஃபைல்களைத் தேர்ந்தெடுக்கவும் (2 அல்லது அதற்கு மேல்):", type="pdf", accept_multiple_files=True, key="merge")
    
    if multi_pdfs and len(multi_pdfs) >= 2:
        if st.button("🔗 ஒன்றாக இணைக்கவும் (Merge PDFs)", type="primary"):
            merger = PdfWriter()
            for pdf in multi_pdfs:
                merger.append(pdf)
                
            merged_stream = io.BytesIO()
            merger.write(merged_stream)
            merged_data = merged_stream.getvalue()
            
            st.success(f"✅ {len(multi_pdfs)} PDF ஃபைல்கள் வெற்றிகரமாக இணைக்கப்பட்டுவிட்டன!")
            st.download_button(
                label="📥 இணைக்கப்பட்ட PDF-ஐ டவுன்லோட் செய் (Download)",
                data=merged_data,
                file_name="HelpTech_Merged_Document.pdf",
                mime="application/pdf"
            )

st.divider()
st.caption("© 2026 Help Tech Digital Solutions | Free Online Tool")
