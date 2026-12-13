// Public Cloudflare site token. Set to an empty string to disable reporting.
const siteToken = '6b680ae06db64dcc9d3238c061f56226';

if (location.origin === 'https://junyanwang77.com' && siteToken) {
  const beacon = document.createElement('script');
  beacon.type = 'module';
  beacon.async = true;
  beacon.src = 'https://static.cloudflareinsights.com/beacon.min.js';
  beacon.dataset.cfBeacon = JSON.stringify({ token: siteToken });
  document.body.append(beacon);
}
