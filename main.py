# import streamlit as st
# import requests
# import base64
# from io import BytesIO
# from PIL import Image

# st.set_page_config(layout="wide")
# st.title("Document Viewer (FastAPI + Streamlit)")

# API_URL = "http://127.0.0.1:8000/entire_extraction/"

# uploaded_file = st.file_uploader(
#     "Upload a PDF / DOC / DOCX / TIFF file",
#     type=["pdf", "doc", "docx", "tiff", "tif"]
# )

# col1, col2 = st.columns(2)

# response = None  # placeholder to avoid variable reference issue


# if uploaded_file:
#     st.write("### File Uploaded Successfully")

#     if st.button("Convert & View Document"):
#         with st.spinner("Processing document..."):

#             # Send file to FastAPI
#             files = {"file": (uploaded_file.name, uploaded_file, uploaded_file.type)}
#             response = requests.post(API_URL, files=files)

#             # ----------- LEFT PANEL: IMAGES -----------
#             with col1:
#                 st.subheader("Document Pages")

#                 if response.status_code == 200:
#                     data = response.json()

#                     if data.get("status") == "success":
#                         st.success(f"Total Pages: {data.get('total_pages')}")

#                         # Display images
#                         for idx, img_b64 in enumerate(data.get("images", [])):
#                             try:
#                                 img_bytes = base64.b64decode(img_b64)
#                                 img = Image.open(BytesIO(img_bytes))
#                                 st.image(img, caption=f"Page {idx+1}", use_column_width=True)
#                             except Exception as e:
#                                 st.error(f"Error loading page {idx+1}: {e}")
#                     else:
#                         st.error("API Error: " + data.get("message", "Unknown error"))
#                 else:
#                     st.error(f"API Request Failed: {response.status_code}")


# # ---------- RIGHT PANEL: EXTRACTED DATA (JSON VIEWER) ----------
# with col2:
#     st.subheader("Extracted Info")

#     if response and response.status_code == 200:
#         data = response.json()

#         if data.get("status") == "success":

#             st.success("Extraction Completed ✔")

#             extracted_data = data.get("results", [])

#             # ⭐ Pretty JSON Viewer ⭐
#             st.json(extracted_data)

#         else:
#             st.error("API Error: " + data.get("message", "Unknown error"))
#     else:
#         st.info("Extracted datas will reflext here...")



def flatten_json(nested_json, parent_key="", sep="."):
    items = {}

    if isinstance(nested_json, dict):
        for key, value in nested_json.items():
            new_key = f"{parent_key}{sep}{key}" if parent_key else key

            if isinstance(value, dict):
                items.update(flatten_json(value, new_key, sep=sep))

            elif isinstance(value, list):
                for i, item in enumerate(value):
                    list_key = f"{new_key}[{i}]"
                    if isinstance(item, (dict, list)):
                        items.update(flatten_json(item, list_key, sep=sep))
                    else:
                        items[list_key] = item
            else:
                items[new_key] = value

    return items



import streamlit as st
import requests
import base64
from io import BytesIO
from PIL import Image

st.set_page_config(layout="wide")
st.title("Document Extraction (FastAPI + Streamlit)")

# API_URL = "http://127.0.0.1:8000/entire_extraction/"
# API_URL="http://127.0.0.1:8000/convert-doc-to-images"
API_URL="https://test-web-app-extraction.onrender.com/convert-doc-to-images"

uploaded_file = st.file_uploader(
    "Upload a PDF / DOC / DOCX / TIFF file",
    type=["pdf", "doc", "docx", "tiff", "tif"]
)

col1, col2 = st.columns(2)

response = None


# ---------- FILE UPLOAD ----------
if uploaded_file:
    st.write("### File Uploaded Successfully")

    if st.button("Convert & View Document"):
        with st.spinner("Processing document..."):

            files = {"file": (uploaded_file.name, uploaded_file, uploaded_file.type)}
            response = requests.post(API_URL, files=files)

            # ---------- LEFT SIDE: IMAGES ----------
            with col1:
                st.subheader("Document Pages")

                if response.status_code == 200:
                    data = response.json()
                    if data.get("status") == "success":
                        st.success(f"Total Pages: {data.get('total_pages')}")

                        for idx, img_b64 in enumerate(data.get("images", [])):
                            try:
                                img_bytes = base64.b64decode(img_b64)
                                img = Image.open(BytesIO(img_bytes))
                                st.image(img, caption=f"Page {idx+1}", use_column_width=True)
                            except Exception as e:
                                st.error(f"Error loading page {idx+1}: {e}")
                    else:
                        st.error("API Error: " + data.get("message", "Unknown error"))
                else:
                    st.error(f"API Request Failed: {response.status_code}")


# ---------- RIGHT SIDE: PROPER FORM UI ----------
# with col2:
#     st.subheader("Extracted Data")

#     if response and response.status_code == 200:
#         data = response.json()

#         if data.get("status") == "success":
#             st.success("Extraction Completed ✔")

#             extracted_data = data.get("results", [])

#             # If results is a list of dicts → display each
#             if isinstance(extracted_data, list):
#                 for i, entry in enumerate(extracted_data):
#                     st.markdown(f"### 📌 Page {i+1} Extracted Fields")

#                     # 2-column layout for form fields
#                     left, right = st.columns(2)

#                     keys = list(entry.keys())
#                     mid = len(keys) // 2

#                     with left:
#                         for key in keys[:mid]:
#                             st.text_input(key, str(entry[key] or ""), key=f"{key}_{i}_L")

#                     with right:
#                         for key in keys[mid:]:
#                             st.text_input(key, str(entry[key] or ""), key=f"{key}_{i}_R")

#             else:
#                 # Single JSON object case
#                 entry = extracted_data
#                 keys = list(entry.keys())
#                 left, right = st.columns(2)

#                 mid = len(keys) // 2
#                 with left:
#                     for key in keys[:mid]:
#                         st.text_input(key, str(entry[key] or ""), key=f"{key}_L")

#                 with right:
#                     for key in keys[mid:]:
#                         st.text_input(key, str(entry[key] or ""), key=f"{key}_R")

#         else:
#             st.error("API Error: " + data.get("message", "Unknown error"))
#     else:
#         st.info("Extracted datas will reflext here...")

with col2:
    st.subheader("Extracted Data")

    if response and response.status_code == 200:
        data = response.json()

        if data.get("status") == "success":
            st.success("Extraction Completed ✔")

            all_pages = data.get("results", [])

            for page in all_pages:
                st.markdown(f"### 📄 Page {page.get('page_number')} Extracted Fields")

                extracted = page.get("extracted_data", {})

                # Flatten nested JSON here
                flat_data = flatten_json(extracted)

                # Show in 2-column layout
                left, right = st.columns(2)

                keys = list(flat_data.keys())
                mid = len(keys)//2

                with left:
                    for key in keys[:mid]:
                        st.text_input(key, str(flat_data[key] or ""), key=f"{page['page_number']}_{key}_L")

                with right:
                    for key in keys[mid:]:
                        # st.text_input(key, str(flat_data[key] or ""), key=f"{page['page_number']}_{key}_R")
                        st.text_area(key, str(flat_data[key] or ""), key=f"{page['page_number']}_{key}_R")


        else:
            st.error("API Error: " + data.get("message", "Unknown error"))
    else:
        st.info("Extracted datas will reflext here...")
