from flask import Flask, render_template
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

app = Flask(__name__)

# Load dataset
df = pd.read_csv("Diwali_Sales_Cleaned.csv")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/visualizations')
def visualizations():
    graphs = []

    # Bar Graph: Product Category Distribution
    category_counts = df['Product_Category'].value_counts().reset_index()
    category_counts.columns = ['Product Category', 'Count']
    fig1 = px.bar(category_counts, x='Product Category', y='Count', title='Product Category Distribution')
    graphs.append(('Product Category Distribution', fig1.to_html(full_html=False)))
    
    # Histogram: Amount Distribution
    fig2 = px.histogram(df, x='Amount', nbins=30, title='Distribution of Amount')
    graphs.append(('Distribution of Amount', fig2.to_html(full_html=False)))
    
    # Scatter Plot: Orders vs Amount
    fig3 = px.scatter(df, x='Orders', y='Amount', color='Product_Category', title='Orders vs Amount')
    graphs.append(('Orders vs Amount', fig3.to_html(full_html=False)))
    
    # Line Graph: Total Amount by Age
    age_amount = df.groupby('Age')['Amount'].sum().reset_index()
    fig4 = px.line(age_amount, x='Age', y='Amount', title='Total Amount by Age')
    graphs.append(('Total Amount by Age', fig4.to_html(full_html=False)))
    
    # Heatmap: Correlation Heatmap (Numeric Columns Only)
    numeric_df = df.select_dtypes(include=['number'])
    fig5 = go.Figure(data=go.Heatmap(z=numeric_df.corr(), x=numeric_df.columns, y=numeric_df.columns, colorscale='RdBu'))
    fig5.update_layout(title='Correlation Heatmap')
    graphs.append(('Correlation Heatmap', fig5.to_html(full_html=False)))
    
    # Pie Chart: Gender Distribution
    gender_counts = df['Gender'].value_counts().reset_index()
    gender_counts.columns = ['Gender', 'Count']
    fig6 = px.pie(gender_counts, names='Gender', values='Count', title='Gender Distribution')
    graphs.append(('Gender Distribution', fig6.to_html(full_html=False)))
    
    return render_template('visualizations.html', graphs=graphs)

@app.route('/missing')
def missing():
    missing_values = df.isnull().sum()
    missing_df = pd.DataFrame({'Column': missing_values.index, 'Missing Values': missing_values.values})
    table_html = missing_df.to_html(index=False, classes="table table-striped")
    return render_template('missing.html', tables=table_html.strip())

@app.route('/head')
def head():
    head_df = df.head()
    table_html = head_df.to_html(index=False, classes="table table-striped")
    return render_template('head.html', tables=table_html.strip())

@app.route('/product_category')
def product_category():
    category_counts = df['Product_Category'].value_counts().reset_index()
    category_counts.columns = ['Product Category', 'Count']
    fig = px.bar(category_counts, x='Product Category', y='Count', title='Product Category Distribution')
    return render_template('graph.html', graph_name="Product Category Distribution", graph_html=fig.to_html(full_html=False))

@app.route('/amount_distribution')
def amount_distribution():
    fig = px.histogram(df, x='Amount', nbins=30, title='Distribution of Amount')
    return render_template('graph.html', graph_name="Amount Distribution", graph_html=fig.to_html(full_html=False))

@app.route('/orders_vs_amount')
def orders_vs_amount():
    fig = px.scatter(df, x='Orders', y='Amount', color='Product_Category', title='Orders vs Amount')
    return render_template('graph.html', graph_name="Orders vs Amount", graph_html=fig.to_html(full_html=False))

@app.route('/total_amount_by_age')
def total_amount_by_age():
    age_amount = df.groupby('Age')['Amount'].sum().reset_index()
    fig = px.line(age_amount, x='Age', y='Amount', title='Total Amount by Age')
    return render_template('graph.html', graph_name="Total Amount by Age", graph_html=fig.to_html(full_html=False))

@app.route('/correlation_heatmap')
def correlation_heatmap():
    numeric_df = df.select_dtypes(include=['number'])
    fig = go.Figure(data=go.Heatmap(z=numeric_df.corr(), x=numeric_df.columns, y=numeric_df.columns, colorscale='RdBu'))
    fig.update_layout(title='Correlation Heatmap')
    return render_template('graph.html', graph_name="Correlation Heatmap", graph_html=fig.to_html(full_html=False))

@app.route('/gender_distribution')
def gender_distribution():
    gender_counts = df['Gender'].value_counts().reset_index()
    gender_counts.columns = ['Gender', 'Count']
    fig = px.pie(gender_counts, names='Gender', values='Count', title='Gender Distribution')
    return render_template('graph.html', graph_name="Gender Distribution", graph_html=fig.to_html(full_html=False))

if __name__ == '__main__':
    app.run(debug=True)
