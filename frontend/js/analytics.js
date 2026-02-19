async function loadAnalytics() {
  const data = await apiGet('/analytics');
  if (!data) return;
  new Chart(document.getElementById('demandChart'), {
    type: 'bar',
    data: { labels: data.most_demanded_skills.map(d=>d.skill), datasets: [{ label: 'Demand', data: data.most_demanded_skills.map(d=>d.count), backgroundColor: '#1e4bd1' }] },
    options: { responsive: true }
  });
  new Chart(document.getElementById('alumniChart'), {
    type: 'bar',
    data: { labels: data.active_alumni.map(a=>`#${a.alumni_id}`), datasets: [{ label: 'Sessions', data: data.active_alumni.map(a=>a.sessions), backgroundColor: '#1738a0' }] },
    options: { responsive: true }
  });
  new Chart(document.getElementById('successChart'), {
    type: 'doughnut',
    data: { labels: ['Success','Other'], datasets: [{ data: [data.success_ratio, 100 - data.success_ratio], backgroundColor: ['#1e4bd1','#e5eaf5'] }] },
    options: { responsive: true }
  });
}
loadAnalytics();
