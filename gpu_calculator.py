import streamlit as st
import math

def calculate_memory(parameters, bits):
    """
    Calculate GPU memory requirements for LLMs
    
    Args:
        parameters (float): Number of parameters in billions
        bits (int): Quantization bits
    
    Returns:
        float: Required GPU memory in GB
    """
    if parameters <= 0 or bits <= 0:
        return None
    
    bits_per_byte = 8
    overhead = 1.2
    
    # Convert billions to actual parameter count
    p_actual = parameters * 1e9
    
    # Calculate memory in bytes
    memory_in_bytes = (p_actual * bits) / bits_per_byte
    
    # Convert to GB and apply overhead
    memory_in_gb = (memory_in_bytes / (1024 ** 3)) * overhead
    
    return memory_in_gb

def main():
    # Page configuration
    st.set_page_config(
        page_title="GPU Memory Calculator for LLMs",
        page_icon="⚡️",
        layout="centered"
    )
    
    # Title
    st.title("⚡️GPU Memory Calculator for LLMs")
    
    # Create form
    with st.form("memory_calculator_form"):
        st.subheader("Input Parameters")
        
        # Number of parameters input
        parameters = st.number_input(
            "Number of Parameters (in billions):",
            min_value=0.1,
            max_value=1000.0,
            value=7.0,
            step=0.1,
            format="%.1f",
            help="Enter the number of parameters in billions (e.g., 7.0 for a 7B model)"
        )
        
        # Quantization bits selection
        bits_options = {
            "2-bit": 2,
            "3-bit": 3,
            "4-bit": 4,
            "5-bit": 5,
            "6-bit": 6,
            "8-bit": 8,
            "16-bit (FP16)": 16,
            "32-bit (FP32)": 32
        }
        
        selected_bits_label = st.selectbox(
            "Quantization (bits):",
            options=list(bits_options.keys()),
            index=6,  # Default to 16-bit (FP16)
            help="Select the quantization level for the model"
        )
        
        bits = bits_options[selected_bits_label]
        
        # Calculate button
        submitted = st.form_submit_button("Calculate", type="primary")
        
        if submitted:
            memory_gb = calculate_memory(parameters, bits)
            
            if memory_gb is not None:
                st.success(f"**Required GPU memory: {memory_gb:.2f} GB**")
                
                # Additional information
                col1, col2 = st.columns(2)
                with col1:
                    st.metric("Parameters", f"{parameters}B")
                with col2:
                    st.metric("Quantization", selected_bits_label)
                
                # Memory recommendations
                st.subheader("GPU Recommendations")
                if memory_gb <= 4:
                    st.info("✅ Should fit on most modern GPUs (4GB+ VRAM)")
                elif memory_gb <= 8:
                    st.info("✅ Suitable for mid-range GPUs (8GB+ VRAM)")
                elif memory_gb <= 12:
                    st.warning("⚠️ Requires high-end consumer GPU (12GB+ VRAM)")
                elif memory_gb <= 24:
                    st.warning("⚠️ Requires professional/enthusiast GPU (24GB+ VRAM)")
                elif memory_gb <= 48:
                    st.error("❌ Requires high-end professional GPU (48GB+ VRAM)")
                else:
                    st.error("❌ Requires multiple GPUs or specialized hardware")
                    
            else:
                st.error("Please enter valid inputs.")
    
    # Separator
    st.divider()
    
    # Credits and Disclaimer section
    st.subheader("Credits & Disclaimer")
    disclaimer_text = """
    **Credits:** This Streamlit application is based on the original GPU VRAM Calculator created by Alex188dot.
    
    📦 **Original Repository:** [GPU-VRAM-Calculator](https://github.com/Alex188dot/GPU-VRAM-Calculator)
    
    This tool provides an approximate calculation of memory requirements, but keep in mind that actual requirements may 
    vary depending on additional factors such as:
    - Model architecture
    - GPU teraflops
    - Memory bandwidth
    - Implementation details
    - Runtime overhead
    - Batch size and context length
    
    If you found this tool helpful, please consider starring the original repository and sharing it with others!
    """
    
    st.info(disclaimer_text)
    st.markdown("**Thank you to Alex188dot for creating the original tool!** 🙏")

if __name__ == "__main__":
    main()