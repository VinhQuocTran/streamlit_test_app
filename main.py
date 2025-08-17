import streamlit as st

def main():
    """
    Main function to run the Streamlit app.
    """
    # --- Page Configuration ---
    st.set_page_config(layout="wide", page_title="Product Selection Process")

    # --- Session State Initialization ---
    if 'current_step' not in st.session_state:
        st.session_state.current_step = 0

    # --- Step Data ---
    steps = ["Pick Category", "Pick Subcategory", "Choose Product"]
    
    # --- SVG Generator Function ---
    def create_step_svg(text, fill_color):
        """
        Generates an SVG string for a single step with a rectangle and arrow.
        """
        # Define SVG dimensions
        svg_width = 200
        svg_height = 50
        arrow_head_size = 20
        rectangle_width = svg_width - arrow_head_size
        
        # Create the SVG path for the shape
        path_d = f"M0,0 h{rectangle_width} l{arrow_head_size},{svg_height/2} l-{arrow_head_size},{svg_height/2} h-{rectangle_width} z"
        
        svg_string = f"""
        <svg width="{svg_width}" height="{svg_height}">
          <path d="{path_d}" fill="{fill_color}" />
          <text x="{rectangle_width/2}" y="{svg_height/2}" dominant-baseline="middle" text-anchor="middle" fill="white" font-size="14" font-weight="bold" font-family="Arial, sans-serif">
            {text}
          </text>
        </svg>
        """
        print(svg_string)
        return svg_string

    # --- Main App Layout ---
    st.title("Product Selection Process")

    # Layout the SVG step indicators using columns
    cols = st.columns(len(steps))

    active_color = "#0f9d58"  # Green
    inactive_color = "#7dadf9"  # Blue

    for i, step_name in enumerate(steps):
        with cols[i]:
            fill_color = active_color if st.session_state.current_step == i else inactive_color
            svg_code = create_step_svg(step_name, fill_color)
            st.html(svg_code)
            
    st.divider()

    # --- Conditional UI based on the Current Step ---
    if st.session_state.current_step == 0:
        st.write("### Step 1: Pick a Category")
        st.write("Please select the product category you are interested in.")
        selected_category = st.selectbox("Select a category:", ["Electronics", "Home Goods", "Apparel"])
        
        if st.button("Next: Pick Subcategory"):
            st.session_state.current_step = 1
            st.rerun()

    elif st.session_state.current_step == 1:
        st.write("### Step 2: Pick a Subcategory")
        st.write("Now, please narrow down your selection by choosing a subcategory.")
        selected_subcategory = st.selectbox("Select a subcategory:", ["Laptops", "Smartphones", "Accessories"])
        
        col_back, col_next = st.columns(2)
        with col_back:
            if st.button("Back: Pick Category"):
                st.session_state.current_step = 0
                st.rerun()
        with col_next:
            if st.button("Next: Choose Product"):
                st.session_state.current_step = 2
                st.rerun()

    elif st.session_state.current_step == 2:
        st.write("### Step 3: Choose Product")
        st.write("Finally, choose the specific product you wish to purchase.")
        selected_product = st.selectbox("Select a product:", ["Product A", "Product B", "Product C"])
        
        if st.button("Back: Pick Subcategory"):
            st.session_state.current_step = 1
            st.rerun()

        st.success("Process complete! You have successfully selected a product.")

if __name__ == "__main__":
    main()