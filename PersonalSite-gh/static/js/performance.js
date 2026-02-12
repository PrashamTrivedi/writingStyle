// Performance monitoring and optimization utilities
(function() {
  'use strict';

  // Type checking helper
  function hasGtag() {
    // @ts-ignore - gtag is loaded by Google Analytics
    return typeof window !== 'undefined' && typeof window.gtag === 'function';
  }

  // Web Vitals tracking
  function trackWebVitals() {
    // Track First Contentful Paint
    if ('PerformanceObserver' in window) {
      new PerformanceObserver((list) => {
        for (const entry of list.getEntries()) {
          if (entry.name === 'first-contentful-paint') {
            console.log('FCP:', entry.startTime);
            // Send to analytics if needed
            if (hasGtag()) {
              // @ts-ignore - gtag is loaded by Google Analytics
              window.gtag('event', 'web_vitals', {
                event_category: 'performance',
                event_label: 'FCP',
                value: Math.round(entry.startTime)
              });
            }
          }
        }
      }).observe({entryTypes: ['paint']});

      // Track Largest Contentful Paint
      new PerformanceObserver((list) => {
        for (const entry of list.getEntries()) {
          console.log('LCP:', entry.startTime);
          if (hasGtag()) {
            // @ts-ignore - gtag is loaded by Google Analytics
            window.gtag('event', 'web_vitals', {
              event_category: 'performance',
              event_label: 'LCP',
              value: Math.round(entry.startTime)
            });
          }
        }
      }).observe({entryTypes: ['largest-contentful-paint']});

      // Track Cumulative Layout Shift
      let clsValue = 0;
      new PerformanceObserver((list) => {
        for (const entry of list.getEntries()) {
          // Type guard for layout shift entries
          if (entry.entryType === 'layout-shift' && 'hadRecentInput' in entry && 'value' in entry) {
            if (!entry.hadRecentInput) {
              // @ts-ignore - value exists on layout shift entries
              clsValue += Number(entry.value);
            }
          }
        }
        console.log('CLS:', clsValue);
        if (hasGtag()) {
          // @ts-ignore - gtag is loaded by Google Analytics
          window.gtag('event', 'web_vitals', {
            event_category: 'performance',
            event_label: 'CLS',
            value: Math.round(clsValue * 1000)
          });
        }
      }).observe({entryTypes: ['layout-shift']});
    }
  }

  // Lazy load images
  function setupLazyLoading() {
    if ('IntersectionObserver' in window) {
      const imageObserver = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
          if (entry.isIntersecting) {
            const img = entry.target;
            if (img instanceof HTMLImageElement && img.dataset.src) {
              img.src = img.dataset.src;
              img.classList.remove('lazy');
              imageObserver.unobserve(img);
            }
          }
        });
      });

      document.querySelectorAll('img[data-src]').forEach(img => {
        imageObserver.observe(img);
      });
    }
  }

  // Prevent layout shifts by ensuring images have dimensions
  function preventLayoutShifts() {
    // Handle images without explicit dimensions
    const images = document.querySelectorAll('img:not([width]):not([height])');
    images.forEach(function(img) {
      if (img instanceof HTMLImageElement) {
        // Set default styles to prevent layout shift
        if (!img.style.width && !img.style.height && !img.width && !img.height) {
          img.style.maxWidth = '100%';
          img.style.height = 'auto';
          
          // For list item images, set consistent dimensions
          if (img.closest('.list-item')) {
            img.style.width = '100%';
            img.style.maxWidth = '200px';
            img.style.height = '150px';
            img.style.objectFit = 'cover';
          }
        }
        
        // Add load event to handle any remaining layout shifts
        img.addEventListener('load', function() {
          // Trigger a reflow to stabilize layout
          const display = this.style.display;
          this.style.display = 'none';
          this.offsetHeight; // Force reflow
          this.style.display = display || '';
        }, { once: true });
      }
    });

    // Optimize font loading to prevent layout shifts
    if ('fonts' in document) {
      // Use font loading API if available
      Promise.all([
        document.fonts.load('400 1em Inter'),
        document.fonts.load('400 1em "JetBrains Mono"')
      ]).then(function() {
        document.body.classList.add('fonts-loaded');
      }).catch(() => {
        // Fonts failed to load, but continue
        console.log('Some fonts failed to load');
      });
    }
  }

  // Preload critical resources
  function preloadCriticalResources() {
    const criticalResources = [
      '/css/main.css',
      '/css/custom.css'
    ];

    criticalResources.forEach(resource => {
      if (!document.querySelector(`link[href="${resource}"]`)) {
        const link = document.createElement('link');
        link.rel = 'preload';
        link.href = resource;
        link.as = 'style';
        document.head.appendChild(link);
      }
    });
  }

  // Initialize performance optimizations
  function init() {
    // Setup lazy loading immediately
    setupLazyLoading();
    
    // Prevent layout shifts immediately
    preventLayoutShifts();
    
    // Defer non-critical optimizations
    const scheduleIdleCallback = window.requestIdleCallback || ((cb) => setTimeout(cb, 1));
    scheduleIdleCallback(() => {
      trackWebVitals();
      preloadCriticalResources();
    });
    
    // Defer performance logging
    window.addEventListener('load', () => {
      scheduleIdleCallback(() => {
        // Use modern Navigation Timing API instead of deprecated performance.timing
        const navEntries = performance.getEntriesByType('navigation');
        if (navEntries.length > 0) {
          const navTiming = navEntries[0];
          // Type guard for PerformanceNavigationTiming
          if ('loadEventEnd' in navTiming && 'fetchStart' in navTiming && 'domContentLoadedEventEnd' in navTiming) {
            // @ts-ignore - These properties exist on PerformanceNavigationTiming
            const pageLoadTime = Number(navTiming.loadEventEnd) - Number(navTiming.fetchStart);
            // @ts-ignore - These properties exist on PerformanceNavigationTiming
            const domReadyTime = Number(navTiming.domContentLoadedEventEnd) - Number(navTiming.fetchStart);
            
            console.log('Page Load Time:', Math.round(pageLoadTime) + 'ms');
            console.log('DOM Ready Time:', Math.round(domReadyTime) + 'ms');
            
            if (hasGtag()) {
              // @ts-ignore - gtag is loaded by Google Analytics
              window.gtag('event', 'page_load_time', {
                event_category: 'performance',
                event_label: 'total',
                value: Math.round(pageLoadTime)
              });
            }
          }
        }
      });
    });
  }

  // Start when DOM is ready
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();