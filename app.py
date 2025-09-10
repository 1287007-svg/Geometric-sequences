import streamlit as st

def generate_arithmetic_sequence(first_term, common_difference, num_terms):
    """
    Generate an arithmetic sequence given the first term, common difference, and number of terms.
    
    Args:
        first_term (float): The first term of the sequence
        common_difference (float): The common difference between consecutive terms
        num_terms (int): The number of terms to generate
    
    Returns:
        list: The arithmetic sequence as a list of numbers
    """
    sequence = []
    for i in range(num_terms):
        term = first_term + (i * common_difference)
        sequence.append(term)
    return sequence

def generate_geometric_sequence(first_term, common_ratio, num_terms):
    """
    Generate a geometric sequence given the first term, common ratio, and number of terms.
    
    Args:
        first_term (float): The first term of the sequence
        common_ratio (float): The common ratio between consecutive terms
        num_terms (int): The number of terms to generate
    
    Returns:
        list: The geometric sequence as a list of numbers
    """
    sequence = []
    for i in range(num_terms):
        term = first_term * (common_ratio ** i)
        sequence.append(term)
    return sequence

def calculate_geometric_sum(first_term, common_ratio, num_terms):
    """
    Calculate the sum of a geometric series.
    
    Args:
        first_term (float): The first term of the sequence
        common_ratio (float): The common ratio between consecutive terms
        num_terms (int): The number of terms
    
    Returns:
        float: The sum of the geometric series
    """
    if common_ratio == 1:
        return first_term * num_terms
    else:
        return first_term * (1 - common_ratio**num_terms) / (1 - common_ratio)

def format_sequence_display(sequence):
    """
    Format the sequence for display, showing both individual terms and the pattern.
    
    Args:
        sequence (list): The arithmetic sequence to format
    
    Returns:
        str: Formatted string representation of the sequence
    """
    if not sequence:
        return "No sequence generated"
    
    # Format numbers to avoid unnecessary decimals for whole numbers
    formatted_terms = []
    for term in sequence:
        if term == int(term):
            formatted_terms.append(str(int(term)))
        else:
            formatted_terms.append(f"{term:.2f}")
    
    return ", ".join(formatted_terms)

def main():
    # Set page configuration
    st.set_page_config(
        page_title="Sequence Generator",
        page_icon="🔢",
        layout="centered"
    )
    
    # Main title
    st.title("🔢 Sequence Generator")
    st.markdown("Generate arithmetic or geometric sequences with step-by-step calculations.")
    
    # Create input section
    st.header("Sequence Parameters")
    
    # Sequence type selector
    sequence_type = st.radio(
        "Choose sequence type:",
        ["Arithmetic", "Geometric"],
        horizontal=True,
        help="Arithmetic: constant difference between terms | Geometric: constant ratio between terms"
    )
    
    # Input fields in columns for better layout
    col1, col2 = st.columns(2)
    
    with col1:
        first_term = st.number_input(
            "First Term (a₁)",
            value=1.0,
            step=1.0,
            help=f"The first term of the {sequence_type.lower()} sequence"
        )
        
        num_terms = st.number_input(
            "Number of Terms (n)",
            min_value=1,
            max_value=1000,
            value=10,
            step=1,
            help="How many terms to generate (maximum 1000)"
        )
    
    with col2:
        if sequence_type == "Arithmetic":
            parameter = st.number_input(
                "Common Difference (d)",
                value=1.0,
                step=1.0,
                help="The constant difference between consecutive terms"
            )
            # Display formula information
            st.info("Formula: aₙ = a₁ + (n-1)d")
        else:  # Geometric
            parameter = st.number_input(
                "Common Ratio (r)",
                value=2.0,
                step=0.1,
                help="The constant ratio between consecutive terms"
            )
            # Display formula information
            st.info("Formula: aₙ = a₁ × r^(n-1)")
    
    # Validation and sequence generation
    if num_terms > 0:
        try:
            # Debug: Show what num_terms value is being used
            st.write(f"DEBUG: Generating {num_terms} terms")
            
            # Generate the sequence based on type
            if sequence_type == "Arithmetic":
                sequence = generate_arithmetic_sequence(first_term, parameter, num_terms)
            else:  # Geometric
                sequence = generate_geometric_sequence(first_term, parameter, num_terms)
            
            # Display results section
            st.header("Generated Sequence")
            
            # Show sequence information
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("First Term", f"{first_term:g}")
            with col2:
                if sequence_type == "Arithmetic":
                    st.metric("Common Difference", f"{parameter:g}")
                else:
                    st.metric("Common Ratio", f"{parameter:g}")
            with col3:
                if sequence:
                    last_term = sequence[-1]
                    st.metric("Last Term", f"{last_term:g}")
            
            # Display the sequence
            st.subheader("Sequence:")
            formatted_sequence = format_sequence_display(sequence)
            st.code(formatted_sequence, language=None)
            
            # Show additional information
            with st.expander("📊 Sequence Details"):
                st.write(f"**Sequence type:** {sequence_type}")
                st.write(f"**Number of terms:** {len(sequence)}")
                st.write(f"**First term (a₁):** {first_term:g}")
                
                if sequence_type == "Arithmetic":
                    st.write(f"**Common difference (d):** {parameter:g}")
                else:
                    st.write(f"**Common ratio (r):** {parameter:g}")
                    
                if sequence:
                    st.write(f"**Last term (a{len(sequence)}):** {sequence[-1]:g}")
                    
                    # Show sum if reasonable number of terms
                    if len(sequence) <= 100:
                        if sequence_type == "Arithmetic":
                            sequence_sum = sum(sequence)
                            st.write(f"**Sum of all terms:** {sequence_sum:g}")
                            st.write(f"**Sum formula:** n/2 × (first term + last term) = {len(sequence)}/2 × ({first_term:g} + {sequence[-1]:g}) = {sequence_sum:g}")
                        else:  # Geometric
                            geometric_sum = calculate_geometric_sum(first_term, parameter, len(sequence))
                            st.write(f"**Sum of all terms:** {geometric_sum:g}")
                            if parameter == 1:
                                st.write(f"**Sum formula:** n × a₁ = {len(sequence)} × {first_term:g} = {geometric_sum:g}")
                            else:
                                st.write(f"**Sum formula:** a₁ × (1 - r^n) / (1 - r) = {first_term:g} × (1 - {parameter:g}^{len(sequence)}) / (1 - {parameter:g}) = {geometric_sum:g}")
            
            # Show step-by-step calculation for first few terms
            with st.expander("🔍 Step-by-step Calculation"):
                if sequence_type == "Arithmetic":
                    st.write("**Term calculation using formula aₙ = a₁ + (n-1)d:**")
                    
                    # Show calculation for first 5 terms or all terms if less than 5
                    terms_to_show = min(5, len(sequence))
                    for i in range(terms_to_show):
                        term_number = i + 1
                        calculation = f"a{term_number} = {first_term:g} + ({term_number-1}) × {parameter:g} = {first_term:g} + {(term_number-1) * parameter:g} = {sequence[i]:g}"
                        st.code(calculation)
                    
                    if len(sequence) > 5:
                        st.write("...")
                        # Show last term calculation
                        last_index = len(sequence) - 1
                        last_term_num = len(sequence)
                        calculation = f"a{last_term_num} = {first_term:g} + ({last_index}) × {parameter:g} = {first_term:g} + {last_index * parameter:g} = {sequence[last_index]:g}"
                        st.code(calculation)
                else:  # Geometric
                    st.write("**Term calculation using formula aₙ = a₁ × r^(n-1):**")
                    
                    # Show calculation for first 5 terms or all terms if less than 5
                    terms_to_show = min(5, len(sequence))
                    for i in range(terms_to_show):
                        term_number = i + 1
                        if i == 0:
                            calculation = f"a{term_number} = {first_term:g} × {parameter:g}^({term_number-1}) = {first_term:g} × {parameter:g}^0 = {first_term:g} × 1 = {sequence[i]:g}"
                        else:
                            calculation = f"a{term_number} = {first_term:g} × {parameter:g}^({term_number-1}) = {first_term:g} × {parameter**(term_number-1):g} = {sequence[i]:g}"
                        st.code(calculation)
                    
                    if len(sequence) > 5:
                        st.write("...")
                        # Show last term calculation
                        last_index = len(sequence) - 1
                        last_term_num = len(sequence)
                        calculation = f"a{last_term_num} = {first_term:g} × {parameter:g}^({last_index}) = {first_term:g} × {parameter**last_index:g} = {sequence[last_index]:g}"
                        st.code(calculation)
                    
        except Exception as e:
            st.error(f"An error occurred while generating the sequence: {str(e)}")
    else:
        st.warning("Please enter a valid number of terms (greater than 0).")
    
    # Footer with information
    st.markdown("---")
    st.markdown(
        """
        **About Sequences:**
        
        **Arithmetic Sequences:** Each term is obtained by adding a constant difference to the previous term.
        - **Formula:** aₙ = a₁ + (n-1)d
        - **Sum formula:** S = n/2 × (first term + last term)
        
        **Geometric Sequences:** Each term is obtained by multiplying the previous term by a constant ratio.
        - **Formula:** aₙ = a₁ × r^(n-1)
        - **Sum formula:** S = a₁ × (1 - r^n) / (1 - r) for r ≠ 1, or S = n × a₁ for r = 1
        
        *Created with Streamlit*
        """
    )

if __name__ == "__main__":
    main()
