import streamlit as st
from dotenv import dotenv_values
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from supabase import create_client, Client


config = dotenv_values(".env")

supabase_url = config["SUPABASE_URL"]
supabase_key = config["SUPABASE_KEY"]
supabase: Client = create_client(supabase_url, supabase_key)

st.title("Doctor's Dashboard")

with st.form("Patients' Bio-Data Form"):
    st.header("Patients' Medical Records")

    st.subheader("Patents' Bio-data")
    first_name = st.text_input("First Name:")
    last_name = st.text_input("Last Name:")
    age = st.text_input("Age:")
    DOB = st.text_input("District of Birth: ")
    POR = st.text_input("Place of residence:")
    submitted = st.form_submit_button("Submit Bio-data")
    if submitted:
        
        if first_name and last_name and age and DOB and POR:
            data = {
                "First_Name": first_name,
                "Last_Name": last_name,
                "Age": int(age),
                "District_Of_Birth": DOB,
                "Place_Of_Residence": POR
            }
            res = supabase.table("patients_Bio_Data").insert(data).execute()
            if res.data:
                st.success("Patient bio-data submitted successfully!")
                st.write("Saved record:", res.data)
            else:
                st.error("Failed to insert data. Check your RLS policies.")
        else:
            st.warning("Please fill all fields before submitting.")
            st.success("Patients' Bio-data submitted successfully!")         
st.write("\n")

st.subheader("All Patients")
patients = supabase.table("patients_Bio_Data").select("*").execute().data

if patients:
    for patient in patients:
        full_name = f"{patient['First_Name']} {patient['Last_Name']}"
        with st.expander(
            f"{full_name} (Age {patient['Age']})"
        ):
            st.write(
                f"**District of Birth:** {patient['District_Of_Birth']}"
                )
            st.write(
                f"**Place of Residence:** {patient['Place_Of_Residence']}"
                )

            new_first_name = st.text_input(
                "Edit First Name",
                patient["First_Name"],
                key=f"fname_{patient['Pat_Id']}"
            )
            new_last_name = st.text_input(
                "Edit Last Name",
                patient["Last_Name"],
                key=f"lname_{patient['Pat_Id']}"
            )
            new_age = st.number_input(
                "Edit Age", 
                value=patient["Age"],
                key=f"age_{patient['Pat_Id']}"
            )
            new_district = st.text_input(
                "Edit District of Birth",
                patient["District_Of_Birth"],
                key=f"district_{patient['Pat_Id']}"
            )
            new_residence = st.text_input(
                "Edit Place of Residence",
                patient["Place_Of_Residence"],
                key=f"residence_{patient['Pat_Id']}"
            )

            col1, col2 = st.columns(2)

            with col1:
                if st.button("Update", key=f"update_{patient['Pat_Id']}"):
                    update_payload = {
                        "First_Name": new_first_name,
                        "Last_Name": new_last_name,
                        "Age": new_age,
                        "District_Of_Birth": new_district,
                        "Place_Of_Residence": new_residence,
                    }
                    update_res = (
                        supabase.table("patients_Bio_Data")
                        .update(update_payload)
                        .eq("Pat_Id", patient["Pat_Id"])  
                        .execute()
                    )
                    if update_res.data:
                        st.success("Patient record updated successfully!")
                        st.rerun()
                    else:
                        st.error("Failed to update record.")

            with col2:
                if st.button("Delete", key=f"delete_{patient['Pat_Id']}"):
                    delete_res = (
                        supabase.table("patients_Bio_Data")
                        .delete()
                        .eq("Pat_Id", patient["Pat_Id"])
                        .execute()
                    )
                    if delete_res.data:
                        st.success("Patient record deleted successfully!")
                        st.rerun()
                    else:
                        st.error("Failed to delete record.")
else:
    st.info("No patient records found.")

    
st.write("\n")
st.subheader("Patients' Diagnosis")

with st.expander("Add New Patient Diagnosis Record"):
    pat_id = st.text_input("Patient's ID:")
    complain = st.text_area("Patient's Complain:")
    diagnosis = st.text_area("Doctor's Diagnosis:")
    prev_drug = st.text_area("Previous Drug Used:")
    observations = st.text_area("Doctor's Observations:")
    prescription = st.text_area("Doctor's Prescription:")

    if st.button("Save Patient Diagnosis"):
        if pat_id and complain and diagnosis:
            diagnosis_data = {
                "Pat_Id": pat_id,
                "Pat_Complain": complain,
                "Doc_Diagnosis": diagnosis,
                "Prev_Drug_Used": prev_drug,
                "Doc_Observation": observations,
                "Doc_Prescription": prescription,
            }
            insert_res = supabase.table(
                "Patient_Diagonsis"
                ).insert(diagnosis_data).execute()
            if insert_res.data:
                st.success("Diagnosis record saved successfully!")
                st.rerun()
            else:
                st.error("Failed to save record.")
        else:
            st.warning("Patient ID, Complain, and Diagnosis are required.")

st.subheader("All Diagnosis Records")
records = supabase.table("Patient_Diagonsis").select("*").execute().data

if records:
    for i, record in enumerate(records):
        with st.expander(
            f"Diagnosis Record for Patient {record['Pat_Id']} #{i+1}"
                         ):
            st.write(f"Complain: {record['Pat_Complain']}")
            st.write(f"Diagnosis: {record['Doc_Diagonsis']}")
            st.write(f"Drug: {record['Prev_Drug_Used']}")
            st.write(f"Observations: {record['Doc_Observation']}")
            st.write(f"Prescription: {record['Doc_Prescription']}")

            # Edit Form 
            new_complain = st.text_area(
                "Edit Complain",
                record["Pat_Complain"],
                key=f"complain_{record['Pat_Id']}_{i}"
            )
            new_diagnosis = st.text_area(
                "Edit Diagnosis",
                record["Doc_Diagonsis"],
                key=f"diagnosis_{record['Pat_Id']}_{i}"
            )
            new_prev_drug = st.text_area(
                "Edit Previous Drug",
                record["Prev_Drug_Used"],
                key=f"prevdrug_{record['Pat_Id']}_{i}"
            )
            new_observations = st.text_area(
                "Edit Observations",
                record["Doc_Observation"],
                key=f"obs_{record['Pat_Id']}_{i}"
            )
            new_prescription = st.text_area(
                "Edit Prescription",
                record["Doc_Prescription"],
                key=f"presc_{record['Pat_Id']}_{i}"
            )

            col3, col4 = st.columns(2)

            with col3:
                if st.button("Update", key=f"update_{record['Pat_Id']}_{i}"):
                    update_diagnosis_data = {
                        "Pat_Complain": new_complain,
                        "Doc_Diagonsis": new_diagnosis,
                        "Prev_Drug_Used": new_prev_drug,
                        "Doc_Observation": new_observations,
                        "Doc_Prescription": new_prescription,
                    }
                    update_res = (
                        supabase.table("Patient_Diagonsis")
                        .update(update_diagnosis_data)
                        .eq("Patients_Id", record["Patients_Id"])
                        .execute()
                    )
                    if update_res.data:
                        st.success("Diagonsis record updated successfully!")
                        st.rerun()
                    else:
                        st.error("Failed to update record.")

            with col4:
                if st.button(
                    "Delete", key=f"delete_{record['Patients_Id']}_{i}"
                ):
                    delete_res = (
                        supabase.table("Patient_Diagonsis")
                        .delete()
                        .eq("Patients_Id", record["Patients_Id"])
                        .execute()
                    )
                    if delete_res.data:
                        st.success("Diagnosis record deleted successfully!")
                        st.rerun()
                    else:
                        st.error("Failed to delete record.")
else:
    st.info("No diagnosis records found.")


st.write("\n")

# Assistant Chatbot for the patient
st.header("AI Medical Assistant Chatbot")

system_message = SystemMessage(
    content="""
    You are a helpful medical AI assistant.
    You help doctors by answering their questions about new complications
    explained by the patients inorder to provide better treatment.
    """)


if "llm" not in st.session_state:
    llm = ChatGroq(
        api_key=config["GROQ_API_KEY"],
        model_name=config["GROQ_API_MODEL"],
        temperature=0.1,
        max_tokens=131_072,
    )
    st.session_state.llm = llm
else:
    llm = st.session_state.llm
    
    
if "doctor_messages" not in st.session_state:
    st.session_state.doctor_messages = [system_message]
    
for doc_message in st.session_state.doctor_messages:
    if isinstance(doc_message, HumanMessage):
        with st.chat_message("role"):
            st.write(doc_message.content)
    elif isinstance(doc_message, AIMessage):
        with st.chat_message("assistant"):
            st.write(doc_message.content)
            

def generate_doc_response():
    message = st.session_state.doctor_messages
    response = llm.invoke(message)
    st.session_state.doctor_messages.append(response)
    return response


if prompt := st.chat_input("How can I help you?"):
    st.session_state.doctor_messages.append(HumanMessage(content=prompt))
    response = generate_doc_response()
    st.rerun()
    
