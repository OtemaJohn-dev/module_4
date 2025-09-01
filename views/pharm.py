import streamlit as st
from dotenv import dotenv_values
from supabase import create_client, Client

st.title("Pharmacist's Dashboard")


# def add_drug():
#     st.header("Add New Drug")
#     drug_name = st.text_input("Drug Name")
#     category = st.text_input("Drug Category")
#     quantity = st.number_input("Drug Quantity", min_value=0.0, format="%.2f")
#     if st.button("Add Drug"):
#         if not drug_name:
#             st.error("Please enter the drug name.")
#             return
#         if not category:
#             st.error("Please enter the drug quantity.")
#             return
#         if quantity <= 0:
#             st.error("Please enter a drug quantity.")
#             return
#         st.success(f"Drug '{drug_name}' added successfully!")
        
        
# st.header("Add drug"):

config = dotenv_values(".env")

supabase_url = config["SUPABASE_URL"]
supabase_key = config["SUPABASE_KEY"]
supabase: Client = create_client(supabase_url, supabase_key)


with st.form("Pharmacists_Form"):
    st.header("Available Drugs")

    st.subheader("Available Drugs in the Pharmacy")
    drug_name = st.text_input("Drug Name:")
    category = st.text_input("Drug Category:")
    quantity = st.text_input("quantity:")
    submitted = st.form_submit_button("Add Drug")
    if submitted:
        
        if drug_name and category and quantity:
            data = {
                "drug_name": drug_name,
                "category": category,
                "quantity": quantity,
            }
            res = supabase.table("available_Medicine").insert(data).execute()
            if res.data:
                st.success("Drug added  successfully!")
                st.write("Saved record:", res.data)
            else:
                st.error("Failed to insert data. Check your RLS policies.")
        else:
            st.warning("Please fill all fields before submitting.")
            st.success("Drug added successfully!")         
st.write("\n")

st.subheader("All available Drugs in the Pharmacy")
drugs = supabase.table("available_Medicine").select("*").execute().data

if drugs:
    for drug in drugs:
        drug_details = f"{drug['drug_name']} {drug['category']}"
        with st.expander(
            f"{drug_details} (quantity {drug['quantity']})"
        ):

            new_drug_name = st.text_input(
                "Edit Drug Name",
                drug["drug_name"],
                key=f"dname_{drug['id']}"
            )
            new_category = st.text_input(
                "Edit Drug Category",
                drug["category"],
                key=f"cat_{drug['id']}"
            )
            new_quantity = st.text_input(
                "Edit quantity", 
                value=drug["quantity"],
                key=f"quantity_{drug['id']}"
            )

            col5, col6 = st.columns(2)

            with col5:
                if st.button("Update", key=f"update_{drug['id']}"):
                    update_payload = {
                        "Drug_Name": new_drug_name,
                        "category": new_category,
                        "quantity": new_quantity,
                    }
                    update_res = (
                        supabase.table("available_Medicine")
                        .update(update_payload)
                        .eq("id", drug["id"])  
                        .execute()
                    )
                    if update_res.data:
                        st.success("Patient record updated successfully!")
                        st.rerun()
                    else:
                        st.error("Failed to update record.")

            with col6:
                if st.button("Delete", key=f"delete_{drug['id']}"):
                    delete_res = (
                        supabase.table("available_Medicine")
                        .delete()
                        .eq("id", drug["id"])
                        .execute()
                    )
                    if delete_res.data:
                        st.success("Drug deleted successfully!")
                        st.rerun()
                    else:
                        st.error("Failed to delete drug.")
else:
    st.info("No drug records found.")
