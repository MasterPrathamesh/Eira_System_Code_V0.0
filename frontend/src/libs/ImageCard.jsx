import React, { useState, useEffect } from 'react';
import { ImageIcon, AlertCircle } from 'lucide-react';

const publicKey = import.meta.env.VITE_PUBLIC_KEY;
const urlEndpoint = import.meta.env.VITE_URL_ENDPOINT;

export default function ImageCard({ path, className = '', alt = 'Image', quality = 100 }) {
  const [hasImageKit, setHasImageKit] = useState(false);
  const [imageError, setImageError] = useState(false);
  const [isLoading, setIsLoading] = useState(true);
  
  useEffect(() => {
    // Check if ImageKit is properly configured
    if (publicKey && urlEndpoint) {
      setHasImageKit(true);
      // Dynamically import ImageKit only if configured
      import('imagekitio-react').then(() => {
        setIsLoading(false);
      }).catch((error) => {
        console.warn('ImageKit failed to load:', error);
        setImageError(true);
        setIsLoading(false);
      });
    } else {
      setHasImageKit(false);
      setIsLoading(false);
    }
  }, []);

  // Fallback component
  const ImageFallback = () => (
    <div className={`${className} bg-gradient-to-br from-slate-100 to-slate-200 flex flex-col items-center justify-center text-slate-500`}>
      <ImageIcon className="w-12 h-12 mb-2 opacity-50" />
      <span className="text-sm font-medium">Image unavailable</span>
      <div className="mt-1 text-xs text-center text-slate-400 max-w-48">
        <AlertCircle className="w-3 h-3 inline mr-1" />
        ImageKit not configured
      </div>
    </div>
  );

  // Loading skeleton
  if (isLoading) {
    return (
      <div className={`${className} bg-slate-200 animate-pulse flex items-center justify-center`}>
        <ImageIcon className="w-8 h-8 opacity-50 text-slate-400" />
      </div>
    );
  }

  // Show fallback if ImageKit is not configured or failed to load
  if (!hasImageKit || imageError) {
    return <ImageFallback />;
  }

  // Render ImageKit component only if properly configured
  try {
    const { IKImage, IKContext } = require('imagekitio-react');
    
    return (
      <IKContext publicKey={publicKey} urlEndpoint={urlEndpoint}>
        <IKImage
          path={path}
          width="500"
          height="500"
          className={`${className} aspect-auto object-cover object-center w-full h-full`}
          transformation={[
            {
              quality: quality || 60,
            },
          ]}
          alt={alt}
          loading="lazy"
          lqip={{ active: true, quality: 20 }}
          onError={() => setImageError(true)}
        />
      </IKContext>
    );
  } catch (error) {
    console.warn('ImageKit rendering error:', error);
    return <ImageFallback />;
  }
}