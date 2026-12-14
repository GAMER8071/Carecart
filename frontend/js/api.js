const api = {
  async request(url, options = {}) {
    const response = await fetch(url, {headers: {'Content-Type':'application/json', ...(options.headers || {})}, ...options});
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || 'Request failed');
    return data;
  },
  config: () => api.request('/api/config'),
  products: () => api.request('/api/products'),
  order: data => api.request('/api/orders', {method:'POST', body:JSON.stringify(data)}),
  admin: (url, key, options={}) => api.request(url, {...options, headers:{'X-Admin-Key':key, ...(options.headers || {})}})
};
