"""
Token Usage Dashboard Components
Displays token usage statistics, comparisons, and savings from TOON optimization.
"""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from typing import List, Dict, Any


def render_token_dashboard():
    """Render the complete token usage dashboard."""
    st.markdown("---")
    st.header("📊 Token Usage Analytics Dashboard")
    
    # Check if we have token history
    if not hasattr(st.session_state, 'token_history') or not st.session_state.token_history:
        st.info("💡 No token usage data yet. Start chatting to see analytics!")
        return
    
    token_history = st.session_state.token_history
    
    # Overall Statistics
    st.subheader("📈 Overall Performance")
    render_overall_stats(token_history)
    
    st.markdown("---")
    
    # Interactive Charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🔄 Token Usage Comparison")
        render_comparison_chart(token_history)
    
    with col2:
        st.subheader("💰 Savings Over Time")
        render_savings_chart(token_history)
    
    st.markdown("---")
    
    # Detailed breakdown
    st.subheader("🔍 Token Breakdown by Component")
    render_breakdown_chart(token_history)
    
    st.markdown("---")
    
    # Per-interaction details
    st.subheader("📝 Interaction Details")
    render_interaction_table(token_history)
    
    st.markdown("---")
    
    # Cost estimation
    st.subheader("💵 Cost Estimation")
    render_cost_estimation(token_history)


def render_overall_stats(token_history: List[Dict[str, Any]]):
    """Render overall statistics cards."""
    total_original = sum(t['original_tokens'] for t in token_history)
    total_optimized = sum(t['optimized_tokens'] for t in token_history)
    total_saved = sum(t['tokens_saved'] for t in token_history)
    avg_compression = sum(t['compression_ratio'] for t in token_history) / len(token_history)
    
    col1, col2, col3, col4 = st.columns(4)
    savings_pct = (total_saved / total_original * 100) if total_original > 0 else 0.0
    savings_delta = f"{savings_pct:+.1f}%"
    
    with col1:
        st.metric(
            "Total Interactions",
            len(token_history),
            help="Number of chat interactions tracked"
        )
    
    with col2:
        st.metric(
            "Tokens Saved",
            f"{total_saved:,}",
            delta=savings_delta,
            delta_color="normal",
            help="Total tokens saved with TOON optimization"
        )
    
    with col3:
        st.metric(
            "Avg. Compression",
            f"{avg_compression*100:.1f}%",
            help="Average compression ratio across all interactions"
        )
    
    with col4:
        efficiency_score = (1 - total_optimized / total_original) * 100 if total_original > 0 else 0
        st.metric(
            "Efficiency Score",
            f"{efficiency_score:.1f}%",
            help="Overall token efficiency improvement"
        )


def render_comparison_chart(token_history: List[Dict[str, Any]]):
    """Render before/after comparison chart."""
    total_original = sum(t['original_tokens'] for t in token_history)
    total_optimized = sum(t['optimized_tokens'] for t in token_history)
    total_saved = total_original - total_optimized
    
    # Create comparison bar chart
    fig = go.Figure(data=[
        go.Bar(
            name='Without TOON',
            x=['Total Usage'],
            y=[total_original],
            marker_color='#ff6b6b',
            text=[f"{total_original:,}"],
            textposition='auto'
        ),
        go.Bar(
            name='With TOON',
            x=['Total Usage'],
            y=[total_optimized],
            marker_color='#51cf66',
            text=[f"{total_optimized:,}"],
            textposition='auto'
        )
    ])
    
    fig.update_layout(
        barmode='group',
        height=300,
        showlegend=True,
        yaxis_title="Tokens",
        title=f"Saved {total_saved:,} tokens ({(total_saved/total_original*100):.1f}%)"
    )
    
    st.plotly_chart(fig, use_container_width=True)


def render_savings_chart(token_history: List[Dict[str, Any]]):
    """Render cumulative savings chart over time."""
    cumulative_savings = []
    cumulative = 0
    
    for i, interaction in enumerate(token_history):
        cumulative += interaction['tokens_saved']
        cumulative_savings.append({
            'Interaction': i + 1,
            'Cumulative Savings': cumulative
        })
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=[s['Interaction'] for s in cumulative_savings],
        y=[s['Cumulative Savings'] for s in cumulative_savings],
        mode='lines+markers',
        name='Cumulative Savings',
        line=dict(color='#339af0', width=3),
        marker=dict(size=8),
        fill='tozeroy',
        fillcolor='rgba(51, 154, 240, 0.2)'
    ))
    
    fig.update_layout(
        height=300,
        xaxis_title="Interaction Number",
        yaxis_title="Tokens Saved",
        showlegend=False
    )
    
    st.plotly_chart(fig, use_container_width=True)


def render_breakdown_chart(token_history: List[Dict[str, Any]]):
    """Render detailed breakdown of token usage by component."""
    # Aggregate breakdown data
    total_prompt = sum(t['breakdown']['prompt'] for t in token_history)
    total_context_original = sum(t['breakdown']['context_original'] for t in token_history)
    total_context_optimized = sum(t['breakdown']['context_optimized'] for t in token_history)
    total_response = sum(t['breakdown']['response'] for t in token_history)
    
    # Create side-by-side comparison
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Without TOON**")
        fig1 = go.Figure(data=[go.Pie(
            labels=['Prompt', 'Context', 'Response'],
            values=[total_prompt, total_context_original, total_response],
            hole=0.4,
            marker_colors=['#845ef7', '#ff6b6b', '#339af0']
        )])
        fig1.update_layout(
            height=300,
            showlegend=True,
            annotations=[dict(text='Original', x=0.5, y=0.5, font_size=16, showarrow=False)]
        )
        st.plotly_chart(fig1, use_container_width=True)
    
    with col2:
        st.markdown("**With TOON**")
        fig2 = go.Figure(data=[go.Pie(
            labels=['Prompt', 'Context', 'Response'],
            values=[total_prompt, total_context_optimized, total_response],
            hole=0.4,
            marker_colors=['#845ef7', '#51cf66', '#339af0']
        )])
        fig2.update_layout(
            height=300,
            showlegend=True,
            annotations=[dict(text='Optimized', x=0.5, y=0.5, font_size=16, showarrow=False)]
        )
        st.plotly_chart(fig2, use_container_width=True)
    
    # Context reduction highlight
    context_saved = total_context_original - total_context_optimized
    st.info(f"🎯 Context compression saved **{context_saved:,} tokens** ({(context_saved/total_context_original*100):.1f}% reduction)")


def render_interaction_table(token_history: List[Dict[str, Any]]):
    """Render detailed table of individual interactions."""
    # Prepare data for table
    table_data = []
    for i, interaction in enumerate(token_history, 1):
        table_data.append({
            'ID': i,
            'Question': interaction['prompt'],
            'Original Tokens': interaction['original_tokens'],
            'Optimized Tokens': interaction['optimized_tokens'],
            'Saved': interaction['tokens_saved'],
            'Compression %': f"{interaction['compression_ratio']*100:.1f}%"
        })
    
    st.dataframe(
        table_data,
        use_container_width=True,
        hide_index=True,
        column_config={
            'ID': st.column_config.NumberColumn('ID', width='small'),
            'Question': st.column_config.TextColumn('Question', width='large'),
            'Original Tokens': st.column_config.NumberColumn('Original', format='%d'),
            'Optimized Tokens': st.column_config.NumberColumn('Optimized', format='%d'),
            'Saved': st.column_config.NumberColumn('Saved', format='%d'),
            'Compression %': st.column_config.TextColumn('Compression')
        }
    )


def render_cost_estimation(token_history: List[Dict[str, Any]]):
    """Render cost estimation based on token usage."""
    # OpenAI pricing (approximate, as of 2024)
    PRICING = {
        'gpt-3.5-turbo': {'input': 0.0015 / 1000, 'output': 0.002 / 1000},
        'gpt-4': {'input': 0.03 / 1000, 'output': 0.06 / 1000},
        'gpt-4-turbo': {'input': 0.01 / 1000, 'output': 0.03 / 1000}
    }
    
    col1, col2 = st.columns(2)
    
    with col1:
        selected_model = st.selectbox(
            "Select Model for Cost Estimation",
            options=list(PRICING.keys()),
            index=0
        )
    
    total_original = sum(t['original_tokens'] for t in token_history)
    total_optimized = sum(t['optimized_tokens'] for t in token_history)
    total_saved = total_original - total_optimized
    
    # Estimate costs (assuming 50/50 split between input and output)
    input_tokens_original = total_original * 0.6
    output_tokens_original = total_original * 0.4
    
    input_tokens_optimized = total_optimized * 0.6
    output_tokens_optimized = total_optimized * 0.4
    
    cost_original = (input_tokens_original * PRICING[selected_model]['input'] + 
                     output_tokens_original * PRICING[selected_model]['output'])
    
    cost_optimized = (input_tokens_optimized * PRICING[selected_model]['input'] + 
                      output_tokens_optimized * PRICING[selected_model]['output'])
    
    cost_saved = cost_original - cost_optimized
    
    with col2:
        st.metric(
            "Estimated Cost Savings",
            f"${cost_saved:.4f}",
            delta=f"-{(cost_saved/cost_original*100):.1f}%",
            help=f"Based on {selected_model} pricing"
        )
    
    # Detailed cost breakdown
    col3, col4, col5 = st.columns(3)
    
    with col3:
        st.metric("Original Cost", f"${cost_original:.4f}")
    
    with col4:
        st.metric("Optimized Cost", f"${cost_optimized:.4f}")
    
    with col5:
        # Projected annual savings (assuming current usage)
        if len(token_history) > 0:
            avg_cost_saved_per_interaction = cost_saved / len(token_history)
            projected_annual = avg_cost_saved_per_interaction * 365 * 10  # Assuming 10 interactions/day
            st.metric(
                "Projected Annual Savings*",
                f"${projected_annual:.2f}",
                help="*Assuming 10 interactions per day"
            )
