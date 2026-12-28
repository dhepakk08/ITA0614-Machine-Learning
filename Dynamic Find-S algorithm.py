import ipywidgets as widgets
from IPython.display import display, clear_output

# Initialize outputs
ui_output = widgets.Output()
results_output = widgets.Output()

# Input fields for dimensions
attr_count_input = widgets.BoundedIntText(value=5, min=1, max=10, step=1, description='Attributes:')
rows_count_input = widgets.BoundedIntText(value=5, min=1, max=20, step=1, description='Rows:')
setup_btn = widgets.Button(description="Generate Grid", button_style='info')

inputs_grid = []

def find_s_logic(training_data, attributes):
    hypothesis = ['0'] * attributes
    logs = [f"Initial Hypothesis: {hypothesis}"]

    for i, sample in enumerate(training_data):
        logs.append(f"\nTraining Example {i + 1}: {sample}")
        if sample[-1].strip().lower() in ['yes', 'y', '1', 'true']:
            for j in range(attributes):
                if hypothesis[j] == '0':
                    hypothesis[j] = sample[j]
                elif hypothesis[j] != sample[j]:
                    hypothesis[j] = '?'
            logs.append(f"Updated Hypothesis: {hypothesis}")
        else:
            logs.append("Negative example - Ignored")

    logs.append(f"\nFinal Most Specific Hypothesis: {hypothesis}")
    return "\n".join(logs)

def on_setup_clicked(b):
    global inputs_grid
    with ui_output:
        clear_output()
        num_attrs = attr_count_input.value
        num_rows = rows_count_input.value

        # Headers
        headers = [widgets.Label(value=f"Attr {j+1}", layout=widgets.Layout(width='100px')) for j in range(num_attrs)]
        headers.append(widgets.Label(value="Target (Yes/No)", layout=widgets.Layout(width='120px')))
        header_box = widgets.HBox(headers)

        # Rows
        inputs_grid = []
        row_boxes = []
        for i in range(num_rows):
            row_inputs = [widgets.Text(placeholder=f"Val {j+1}", layout=widgets.Layout(width='100px')) for j in range(num_attrs)]
            # Target value dropdown/text
            target_input = widgets.Dropdown(options=['Yes', 'No'], layout=widgets.Layout(width='120px'))
            row_inputs.append(target_input)
            inputs_grid.append(row_inputs)
            row_boxes.append(widgets.HBox(row_inputs))

        # Solve Button
        solve_btn = widgets.Button(description="Run Find-S", button_style='success')
        solve_btn.on_click(on_solve_clicked)

        display(widgets.VBox([header_box] + row_boxes + [solve_btn]))

def on_solve_clicked(b):
    with results_output:
        clear_output()
        data = []
        num_attrs = attr_count_input.value
        for row in inputs_grid:
            vals = [widget.value.strip() for widget in row]
            data.append(vals)

        result_text = find_s_logic(data, num_attrs)
        print(result_text)

setup_btn.on_click(on_setup_clicked)

# Display setup tools
display(widgets.VBox([
    widgets.HTML("<h4>Configure dataset dimensions:</h4>"),
    widgets.HBox([attr_count_input, rows_count_input, setup_btn]),
    widgets.HTML("<hr/>"),
    ui_output,
    widgets.HTML("<hr/>"),
    results_output
]))