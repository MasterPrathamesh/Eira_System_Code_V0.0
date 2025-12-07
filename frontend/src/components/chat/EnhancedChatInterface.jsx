import React, { useState, useRef, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import ReactMarkdown from 'react-markdown';
import { 
  Bot, 
  User, 
  Copy, 
  Heart, 
  MoreVertical,
  AlertTriangle,
  Brain,
  Shield
} from 'lucide-react';

const EnhancedChatInterface = ({ 
  chatHistory, 
  loading, 
  alert, 
  reference, 
  therapyMode = false,
  crisisLevel = 0 
}) => {
  const [copiedMessageId, setCopiedMessageId] = useState(null);
  const [showMessageMenu, setShowMessageMenu] = useState(null);

  const copyToClipboard = async (text, messageId) => {
    try {
      await navigator.clipboard.writeText(text);
      setCopiedMessageId(messageId);
      setTimeout(() => setCopiedMessageId(null), 2000);
    } catch (err) {
      console.error('Failed to copy text: ', err);
    }
  };

  const getMessageVariants = (isUser) => ({
    initial: { 
      opacity: 0, 
      y: 20, 
      scale: 0.95 
    },
    animate: { 
      opacity: 1, 
      y: 0, 
      scale: 1,
      transition: {
        type: 'spring',
        stiffness: 200,
        damping: 20
      }
    },
    exit: { 
      opacity: 0, 
      y: -10, 
      scale: 0.95 
    }
  });

  const getTherapyIndicator = (content) => {
    // Detect therapy-related keywords to show appropriate indicators
    const therapyKeywords = {
      'cbt': ['thought', 'cognitive', 'behavior', 'evidence', 'challenge'],
      'mindfulness': ['breathe', 'present', 'mindful', 'awareness', 'grounding'],
      'dbt': ['emotion', 'distress', 'skills', 'cope', 'tolerate'],
      'crisis': ['crisis', 'emergency', 'safety', 'help', 'support']
    };

    for (const [type, keywords] of Object.entries(therapyKeywords)) {
      if (keywords.some(keyword => content.toLowerCase().includes(keyword))) {
        return type;
      }
    }
    return null;
  };

  const getTherapyIcon = (type) => {
    const icons = {
      'cbt': Brain,
      'mindfulness': Shield,
      'dbt': Heart,
      'crisis': AlertTriangle
    };
    return icons[type] || Bot;
  };

  const TypingIndicator = () => (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      exit={{ opacity: 0, y: -10 }}
      className="flex items-center space-x-2 p-4"
    >
      <div className="flex items-center justify-center w-10 h-10 bg-gradient-to-r from-primary/10 to-primary/20 rounded-full">
        <Bot className="w-5 h-5 text-primary animate-pulse-gentle" />
      </div>
      <div className="flex items-center space-x-1">
        <span className="text-slate-600 text-sm">Thinking</span>
        <div className="flex space-x-1">
          <div className="typing-dot"></div>
          <div className="typing-dot"></div>
          <div className="typing-dot"></div>
        </div>
      </div>
    </motion.div>
  );

  return (
    <div className="space-y-4 md:space-y-6 pb-4">
      <AnimatePresence mode="popLayout">
        {chatHistory.map((msg, idx) => {
          const isUser = msg.role === 'user';
          const therapyType = !isUser ? getTherapyIndicator(msg.content) : null;
          const TherapyIcon = therapyType ? getTherapyIcon(therapyType) : Bot;
          const messageId = `msg-${idx}`;
          
          return (
            <motion.div
              key={idx}
              variants={getMessageVariants(isUser)}
              initial="initial"
              animate="animate"
              exit="exit"
              layout
              className={`flex ${isUser ? 'justify-end' : 'justify-start'} group`}
            >
              <div className={`relative max-w-xs md:max-w-md lg:max-w-lg xl:max-w-xl ${
                isUser ? 'order-2' : 'order-1'
              }`}>
                {/* Avatar */}
                {!isUser && (
                  <motion.div
                    initial={{ scale: 0 }}
                    animate={{ scale: 1 }}
                    transition={{ delay: 0.1 }}
                    className="flex items-center justify-center w-10 h-10 bg-gradient-to-r from-primary/10 to-primary/20 rounded-full mb-2"
                  >
                    <TherapyIcon className={`w-5 h-5 ${
                      therapyType === 'crisis' ? 'text-red-600' :
                      therapyType === 'cbt' ? 'text-blue-600' :
                      therapyType === 'mindfulness' ? 'text-green-600' :
                      therapyType === 'dbt' ? 'text-pink-600' :
                      'text-primary'
                    }`} />
                  </motion.div>
                )}

                {/* Message Content */}
                <motion.div
                  whileHover={{ scale: 1.01 }}
                  className={`message-bubble ${
                    isUser 
                      ? 'user' 
                      : `assistant ${crisisLevel >= 3 ? 'border-red-200 bg-red-50' : ''}`
                  } ${therapyMode ? 'therapy-indicator' : ''}`}
                >
                  {/* Therapy Mode Indicator */}
                  {!isUser && therapyMode && (
                    <div className="flex items-center space-x-2 mb-2 pb-2 border-b border-slate-100">
                      <div className="w-2 h-2 bg-primary rounded-full animate-pulse-gentle"></div>
                      <span className="text-xs font-medium text-slate-600">
                        {therapyType ? therapyType.toUpperCase() : 'THERAPY'} SESSION
                      </span>
                    </div>
                  )}

                  {/* Message Text */}
                  <div className="relative">
                    {isUser ? (
                      <ReactMarkdown className="prose prose-sm max-w-none">
                        {msg.content}
                      </ReactMarkdown>
                    ) : (
                      <ReactMarkdown 
                        className="prose prose-sm max-w-none text-slate-700"
                        components={{
                          p: ({ children }) => <p className="mb-2 last:mb-0">{children}</p>,
                          strong: ({ children }) => <strong className="font-semibold text-slate-900">{children}</strong>
                        }}
                      >
                        {msg.content}
                      </ReactMarkdown>
                    )}

                    {/* Crisis Alert Banner */}
                    {!isUser && crisisLevel >= 4 && (
                      <motion.div
                        initial={{ opacity: 0, scale: 0.9 }}
                        animate={{ opacity: 1, scale: 1 }}
                        className="mt-3 p-3 bg-red-50 border border-red-200 rounded-lg"
                      >
                        <div className="flex items-center space-x-2">
                          <AlertTriangle className="w-4 h-4 text-red-600 flex-shrink-0" />
                          <p className="text-sm text-red-800 font-medium">
                            Crisis support resources available
                          </p>
                        </div>
                      </motion.div>
                    )}
                  </div>

                  {/* Message Actions */}
                  <AnimatePresence>
                    {showMessageMenu === messageId && (
                      <motion.div
                        initial={{ opacity: 0, scale: 0.9 }}
                        animate={{ opacity: 1, scale: 1 }}
                        exit={{ opacity: 0, scale: 0.9 }}
                        className="absolute top-0 right-0 -mr-12 flex flex-col bg-white rounded-lg shadow-xl border border-slate-200 overflow-hidden"
                      >
                        <button
                          onClick={() => copyToClipboard(msg.content, messageId)}
                          className="flex items-center space-x-2 px-3 py-2 hover:bg-slate-50 text-sm"
                        >
                          <Copy className="w-4 h-4" />
                          <span>Copy</span>
                        </button>
                        {!isUser && (
                          <button className="flex items-center space-x-2 px-3 py-2 hover:bg-slate-50 text-sm">
                            <Heart className="w-4 h-4" />
                            <span>Helpful</span>
                          </button>
                        )}
                      </motion.div>
                    )}
                  </AnimatePresence>
                </motion.div>

                {/* Timestamp & Actions */}
                <div className={`mt-1 flex items-center space-x-2 opacity-0 group-hover:opacity-100 transition-opacity duration-200 ${
                  isUser ? 'justify-end' : 'justify-start'
                }`}>
                  <span className="text-xs text-slate-400">
                    {new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
                  </span>
                  
                  <button
                    onClick={() => setShowMessageMenu(
                      showMessageMenu === messageId ? null : messageId
                    )}
                    className="p-1 hover:bg-slate-100 rounded-full transition-colors"
                  >
                    <MoreVertical className="w-3 h-3 text-slate-400" />
                  </button>

                  {/* Copy Success Indicator */}
                  <AnimatePresence>
                    {copiedMessageId === messageId && (
                      <motion.span
                        initial={{ opacity: 0, scale: 0.8 }}
                        animate={{ opacity: 1, scale: 1 }}
                        exit={{ opacity: 0, scale: 0.8 }}
                        className="text-xs text-green-600 font-medium"
                      >
                        Copied!
                      </motion.span>
                    )}
                  </AnimatePresence>
                </div>
              </div>
            </motion.div>
          );
        })}
      </AnimatePresence>

      {/* Loading State */}
      <AnimatePresence>
        {loading && <TypingIndicator />}
      </AnimatePresence>

      {/* Alert Message */}
      <AnimatePresence>
        {alert && (
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: -10 }}
            className="flex justify-start"
          >
            <div className="message-bubble assistant border-red-200 bg-red-50 text-red-800">
              <div className="flex items-center space-x-2">
                <AlertTriangle className="w-4 h-4 text-red-600 flex-shrink-0" />
                <span>{alert}</span>
              </div>
            </div>
          </motion.div>
        )}
      </AnimatePresence>

      {/* Click outside to close menu */}
      {showMessageMenu && (
        <div
          className="fixed inset-0 z-10"
          onClick={() => setShowMessageMenu(null)}
        />
      )}

      <div ref={reference} />
    </div>
  );
};

export default EnhancedChatInterface;