export default {
  async fetch(request, env) {
    // Get the URL from the request
    const url = new URL(request.url);

    // Try to serve the asset from the ASSETS binding
    try {
      // For directory paths, try to serve index.html
      let pathname = url.pathname;
      if (pathname.endsWith('/')) {
        pathname += 'index.html';
      } else if (!pathname.includes('.')) {
        // If no extension, try with /index.html
        const indexResponse = await env.ASSETS.fetch(new URL(pathname + '/index.html', request.url));
        if (indexResponse.status === 200) {
          return indexResponse;
        }
      }

      // Serve the asset
      const assetResponse = await env.ASSETS.fetch(request);

      // Add cache headers for better performance
      const response = new Response(assetResponse.body, assetResponse);

      // Set cache headers based on file type
      if (pathname.match(/\.(css|js)$/)) {
        response.headers.set('Cache-Control', 'public, max-age=31536000, immutable');
      } else if (pathname.match(/\.(jpg|jpeg|png|gif|svg|webp|ico|woff|woff2|ttf|eot)$/)) {
        response.headers.set('Cache-Control', 'public, max-age=86400');
      } else if (pathname.match(/\.(html|xml)$/)) {
        response.headers.set('Cache-Control', 'public, max-age=3600');
      }

      return response;
    } catch (error) {
      // Return 404 if asset not found
      return new Response('Not Found', { status: 404 });
    }
  }
};
