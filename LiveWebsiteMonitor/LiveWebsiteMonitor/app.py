import streamlit as st
import pandas as pd
import plotly.express as px
from monitor import connect,cycle
st.set_page_config(page_title='Website Pulse',page_icon='🌐',layout='wide')
st.title('Website Pulse | Live Performance Monitor')
st.caption('15 public websites • SQLite • Real measurements from your network')
if st.button('Run live checks now',type='primary'):
    with st.spinner('Checking websites...'): cycle()
if st.button('Refresh dashboard'): st.rerun()
with connect() as c: df=pd.read_sql_query('SELECT * FROM checks ORDER BY checked_at DESC',c)
if df.empty:
    st.info('No measurements yet. Click Run live checks now or start the background monitor.'); st.stop()
df['checked_at']=pd.to_datetime(df.checked_at,utc=True).dt.tz_convert('Asia/Kolkata')
up=df[df.state=='UP']; eligible=df[df.state!='RESTRICTED']; latest=df.drop_duplicates('url')
a,b,c,d=st.columns(4); a.metric('Websites',df.url.nunique()); b.metric('Observed success',f'{100*len(up)/len(eligible):.1f}%' if len(eligible) else 'N/A'); c.metric('Mean successful latency',f'{up.response_ms.mean():.0f} ms' if len(up) else 'N/A'); d.metric('Checks',len(df))
st.caption('Success is measured per check, not continuous uptime. Restrictions are excluded. Latency measures time to response headers, including redirects; network failures do not prove global downtime.')
st.subheader('Latest website status'); st.dataframe(latest[['url','state','status_code','response_ms','checked_at']],hide_index=True,use_container_width=True)
x,y=st.columns(2)
with x:
    st.subheader('Fastest to slowest'); avg=up.groupby('url',as_index=False).response_ms.mean().sort_values('response_ms'); st.plotly_chart(px.bar(avg,x='response_ms',y='url',orientation='h',labels={'response_ms':'Mean latency (ms)'}),use_container_width=True)
with y:
    st.subheader('Check outcomes'); counts=df.state.value_counts().rename_axis('state').reset_index(name='count'); st.plotly_chart(px.pie(counts,names='state',values='count'),use_container_width=True)
st.subheader('Performance by hour (IST)'); hourly=up.assign(hour=up.checked_at.dt.hour).groupby('hour',as_index=False).response_ms.mean(); st.plotly_chart(px.line(hourly,x='hour',y='response_ms',markers=True),use_container_width=True)
st.subheader('Failure comparison'); st.dataframe(df.groupby(['url','state']).size().unstack(fill_value=0),use_container_width=True)
st.download_button('Download real-time dataset (CSV)',df.to_csv(index=False),'live_monitoring.csv','text/csv')
st.caption('For seven-day collection, run monitor.py continuously. Refresh this page to see new records.')
