import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { ImageIcon, AlertCircle } from 'lucide-react';

const SafeImageCard = ({ 
  path, 
  className = '', 
  alt = 'Image', 
  quality = 100,
  fallbackSrc = null,
  showFallback = true 
}) => {
  const [imageError, setImageError] = useState(false);
  const [isLoading, setIsLoading] = useState(true);

  // Check if ImageKit environment variables are available
  const publicKey = import.meta.env.VITE_PUBLIC_KEY;
  const urlEndpoint = import.meta.env.VITE_URL_ENDPOINT;
  const hasImageKitConfig = publicKey && urlEndpoint;

  // Construct image URL
  const getImageUrl = () => {
    if (hasImageKitConfig) {
      // Use ImageKit if configured
      return `${urlEndpoint}/${path}?tr=q-${quality}`;
    } else if (fallbackSrc) {
      // Use fallback source
      return fallbackSrc;
    } else {
      // Try to construct a reasonable fallback
      return `/images/${path}`;
    }
  };

  const handleImageLoad = () => {
    setIsLoading(false);
  };

  const handleImageError = () => {
    setImageError(true);
    setIsLoading(false);
  };

  // Fallback component when image fails to load
  const ImageFallback = () => (
    <motion.div
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      className={`${className} bg-gradient-to-br from-slate-100 to-slate-200 flex flex-col items-center justify-center text-slate-500`}
    >
      <ImageIcon className="w-12 h-12 mb-2 opacity-50" />
      <span className="text-sm font-medium">Image unavailable</span>
      {!hasImageKitConfig && (
        <div className="mt-2 text-xs text-center text-slate-400 max-w-48">
          <AlertCircle className="w-3 h-3 inline mr-1" />
          ImageKit not configured
        </div>
      )}
    </motion.div>
  );

  // Loading skeleton
  const LoadingSkeleton = () => (
    <div className={`${className} bg-slate-200 animate-pulse flex items-center justify-center`}>
      <div className="text-slate-400">
        <ImageIcon className="w-8 h-8 opacity-50" />
      </div>
    </div>
  );

  // Show fallback immediately if no image configuration and no fallback
  if (!hasImageKitConfig && !fallbackSrc && !showFallback) {
    return null;
  }

  // Show fallback if image failed to load
  if (imageError) {
    return showFallback ? <ImageFallback /> : null;
  }

  return (
    <div className="relative">
      {/* Loading skeleton */}
      {isLoading && <LoadingSkeleton />}
      
      {/* Actual image */}
      <motion.img
        src={getImageUrl()}
        alt={alt}
        className={`${className} ${isLoading ? 'opacity-0' : 'opacity-100'} transition-opacity duration-300`}
        onLoad={handleImageLoad}
        onError={handleImageError}
        loading="lazy"
        style={{
          display: isLoading ? 'none' : 'block'
        }}
      />
    </div>
  );
};

export default SafeImageCard;