import streamlit as st
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from utils.llm_config import get_haiku_llm

st.set_page_config(
    page_title="Proof Examiner",
    page_icon="✅",
    layout="wide"
)

st.title("✅ Proof Examiner")

st.markdown("""
Evaluate mathematical proofs using AI-powered analysis.
The system compares a student's proof against a reference proof and provides detailed feedback on correctness, completeness, and clarity.
""")

# Button to reveal input
if 'show_proof_input' not in st.session_state:
    st.session_state.show_proof_input = False

if st.button("Examine Proof", type="primary"):
    st.session_state.show_proof_input = True

if st.session_state.show_proof_input:
    st.divider()

    # Create two columns for reference and student proofs
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Reference Proof")
        reference_proof = st.text_area(
            "Enter the correct/reference proof:",
            height=300,
            placeholder="Enter the correct proof here...",
            help="This is the reference proof that the student's proof will be compared against",
            key="reference_proof"
        )

    with col2:
        st.subheader("Student Proof")
        student_proof = st.text_area(
            "Enter the student's proof:",
            height=300,
            placeholder="Enter the student's proof here...",
            help="This is the proof submitted by the student that needs to be evaluated",
            key="student_proof"
        )

    # Additional context
    st.divider()
    evaluation_focus = st.multiselect(
        "Focus areas for evaluation:",
        ["Correctness", "Completeness", "Clarity", "Logical Flow", "Mathematical Notation", "Assumptions"],
        default=["Correctness", "Completeness", "Clarity"],
        help="Select the aspects you want the evaluation to focus on"
    )

    # Submit button
    if st.button("Submit for Evaluation", type="secondary"):
        if not reference_proof or not student_proof:
            st.error("Please provide both the reference proof and the student's proof!")
        else:
            try:
                with st.spinner("Evaluating proof..."):
                    # Get LLM
                    llm = get_haiku_llm()

                    # Create evaluation prompt
                    focus_areas = ", ".join(evaluation_focus) if evaluation_focus else "all aspects"

                    prompt = PromptTemplate.from_template("""You are an expert mathematics professor evaluating a student's proof.

Reference Proof (Correct):
<reference-proof>{reference_proof}</reference-proof>

Student's Proof:
<student-proof>{student_proof}</student-proof>

Please evaluate the student's proof focusing on: {focus_areas}

Provide a detailed evaluation covering:

1. **Correctness**: Is the proof mathematically correct? Are there any errors in reasoning or calculations?

2. **Completeness**: Does the proof cover all necessary steps? Are there any logical gaps?

3. **Clarity**: Is the proof well-organized and easy to follow? Is the mathematical notation used correctly?

4. **Logical Flow**: Does the proof follow a clear logical progression?

5. **Comparison with Reference**: How does the student's approach compare to the reference proof? Are there alternative valid approaches used?

6. **Specific Feedback**: Point out specific strengths and weaknesses. Highlight any errors or missing steps.

7. **Suggestions for Improvement**: Provide constructive feedback on how the student can improve their proof.

8. **Overall Assessment**: Provide a summary assessment and a suggested grade or rating.

Evaluation:""")

                    # Create chain
                    chain = prompt | llm | StrOutputParser()

                    # Generate evaluation
                    result = chain.invoke({
                        "reference_proof": reference_proof,
                        "student_proof": student_proof,
                        "focus_areas": focus_areas
                    })

                    # Display result
                    st.divider()
                    st.subheader("Evaluation Results")

                    # Create tabs for different sections
                    st.markdown(result)

                    # Download button
                    st.download_button(
                        label="Download Evaluation",
                        data=result,
                        file_name="proof_evaluation.txt",
                        mime="text/plain"
                    )

                    # Option to start over
                    st.divider()
                    if st.button("Evaluate Another Proof"):
                        st.session_state.show_proof_input = False
                        st.rerun()

            except Exception as e:
                st.error(f"An error occurred: {str(e)}")
                st.info("Make sure your AWS credentials are configured correctly and you have access to Bedrock.")

st.divider()

# Instructions section
with st.expander("How to use this tool"):
    st.markdown("""
    1. Click the **"Examine Proof"** button
    2. Enter the **reference proof** (the correct proof) in the left text area
    3. Enter the **student's proof** in the right text area
    4. Select the focus areas for evaluation (optional)
    5. Click **"Submit for Evaluation"** to analyze the proof
    6. The system will provide detailed feedback comparing the student's proof to the reference
    7. You can download the evaluation report using the download button

    **Note:** Make sure your AWS credentials are configured in the `.env` file.

    **Evaluation Criteria:**
    - **Correctness**: Mathematical accuracy and validity of reasoning
    - **Completeness**: Coverage of all necessary steps and logical connections
    - **Clarity**: Organization, readability, and proper notation usage
    - **Logical Flow**: Coherent progression from premises to conclusion
    - **Mathematical Notation**: Proper use of symbols and mathematical language
    - **Assumptions**: Clear statement and validity of any assumptions made
    """)

# Example section
with st.expander("See an example"):
    st.markdown("""
    **Example Reference Proof:**
    ```
    Theorem: The sum of two even numbers is even.

    Proof:
    Let a and b be two even numbers.
    By definition, a = 2m for some integer m, and b = 2n for some integer n.
    Then a + b = 2m + 2n = 2(m + n).
    Since m + n is an integer, a + b is even by definition.
    Therefore, the sum of two even numbers is even. QED
    ```

    **Example Student Proof (with issues):**
    ```
    Let a and b be even numbers.
    Then a + b is also even.
    This is because even + even = even.
    ```

    **What the evaluation might find:**
    - Missing formal definitions
    - Lack of algebraic justification
    - Incomplete logical steps
    - Needs to show why even + even = even, not just state it
    """)
