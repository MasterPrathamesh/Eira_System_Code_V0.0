import React, { useState, useRef, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import PaddingMarging from '../components/ui/PaddingMarging';
import EnhancedChatInterface from '../components/chat/EnhancedChatInterface';
import ChatInput from '../components/chat/ChatInput';
import ChatWelcome from '../components/chat/ChatWelcome';
import TherapyStatusBar from '../components/ui/TherapyStatusBar';
import TherapyDashboard from '../components/ui/TherapyDashboard';
import CrisisSafetyPanel from '../components/ui/CrisisSafetyPanel';
import { useAppContext } from '../context/MainContext';
import useChatApi from '../libs/char_auth';
import useAuthAPI from '../libs/api_auth';
import { useNavigate } from 'react-router-dom';
import { BarChart3, Settings, AlertTriangle } from 'lucide-react';

const Home = () => {
  const {
    chatHistory,
    setChatHistory,
    therapyState,
    therapyActions,
    uiState,
    uiActions,
    addNotification,
    notifications
  } = useAppContext();
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const [alert, setAlert] = useState(null);
  const [showTherapyDashboard, setShowTherapyDashboard] = useState(false);
  const bottomRef = useRef(null);
  const { isTokenValid } = useAuthAPI();
  const { chat } = useChatApi();
  const navigate = useNavigate();

  const handleSend = async e => {
    e.preventDefault();
    setAlert(null);
    if (!input.trim()) return;

    const newHistory = [...chatHistory, { role: 'user', content: input }];
    setChatHistory(newHistory);
    setInput('');
    document.querySelector('textarea').style.height = 'auto';
    setLoading(true);

    try {
      const resp = await chat(input);
      if (resp.success) {
        // Handle enhanced response format from therapy-enabled backend
        const botResponse = {
          role: 'assistant',
          content: resp.response || resp.output || 'I apologize, but I encountered an issue processing your message.',
          timestamp: new Date().toISOString()
        };
        
        setChatHistory(prev => [...prev, botResponse]);
        
        // Update therapy state if response contains therapy data
        if (resp.therapy_mode) {
          therapyActions.setTherapyMode(true);
          if (resp.modality) therapyActions.setCurrentModality(resp.modality);
          if (resp.session_count) therapyActions.updateSessionCount(resp.session_count);
        }
        
        // Handle crisis level updates
        if (resp.crisis_level !== undefined) {
          therapyActions.setCrisisLevel(resp.crisis_level);
          
          if (resp.crisis_level >= 3) {
            addNotification({
              type: 'warning',
              title: 'Support Available',
              message: 'Crisis support resources are available if you need them.'
            });
          }
        }
        
        // Update progress data if available
        if (resp.progress) {
          therapyActions.updateProgress(resp.progress);
        }
        
      } else {
        setAlert(resp.error || 'An error occurred while processing your message.');
        addNotification({
          type: 'error',
          title: 'Connection Error',
          message: 'Unable to send message. Please try again.'
        });
      }
    } catch (error) {
      console.error('Chat error:', error);
      setAlert('Network error. Please check your connection and try again.');
      addNotification({
        type: 'error',
        title: 'Network Error',
        message: 'Unable to connect. Please try again.'
      });
    }

    setLoading(false);
  };

  useEffect(() => {
    if (!isTokenValid()) {
      navigate('/login');
    }
  }, []);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [chatHistory, loading]);

  return (
    <div className="relative h-[100svh] w-full flex flex-col bg-gradient-to-br from-therapy-calm to-white">
      {/* Therapy Status Bar */}
      <TherapyStatusBar
        therapyMode={therapyState.isTherapyMode}
        currentModality={therapyState.currentModality}
        crisisLevel={therapyState.crisisLevel}
        sessionCount={therapyState.sessionCount}
      />

      {/* Background Gradient */}
      <motion.div
        animate={{
          background: [
            'radial-gradient(circle at 20% 80%, #e0f2fe 0%, transparent 50%)',
            'radial-gradient(circle at 80% 20%, #f0f9ff 0%, transparent 50%)',
            'radial-gradient(circle at 40% 40%, #e0f2fe 0%, transparent 50%)'
          ]
        }}
        transition={{ duration: 8, repeat: Infinity, repeatType: 'reverse' }}
        className="absolute inset-0"
      />

      {/* Floating Action Buttons */}
      <div className="fixed bottom-20 right-4 md:right-6 z-40 space-y-3">
        <motion.button
          whileHover={{ scale: 1.1 }}
          whileTap={{ scale: 0.95 }}
          onClick={() => setShowTherapyDashboard(true)}
          className="p-3 bg-primary hover:bg-primary-dark text-white rounded-full shadow-2xl glass"
        >
          <BarChart3 className="w-5 h-5" />
        </motion.button>
        
        <motion.button
          whileHover={{ scale: 1.1 }}
          whileTap={{ scale: 0.95 }}
          onClick={uiActions.toggleSettings}
          className="p-3 bg-slate-600 hover:bg-slate-700 text-white rounded-full shadow-2xl glass"
        >
          <Settings className="w-5 h-5" />
        </motion.button>
        
        {therapyState.crisisLevel >= 3 && (
          <motion.button
            animate={{ scale: [1, 1.1, 1] }}
            transition={{ duration: 2, repeat: Infinity }}
            whileHover={{ scale: 1.15 }}
            whileTap={{ scale: 0.95 }}
            onClick={uiActions.toggleCrisisPanel}
            className="p-3 bg-red-600 hover:bg-red-700 text-white rounded-full shadow-2xl"
          >
            <AlertTriangle className="w-5 h-5" />
          </motion.button>
        )}
      </div>

      {/* Notifications */}
      <AnimatePresence>
        {notifications.map(notification => (
          <motion.div
            key={notification.id}
            initial={{ opacity: 0, y: -50, x: 100 }}
            animate={{ opacity: 1, y: 0, x: 0 }}
            exit={{ opacity: 0, x: 100 }}
            className={`fixed top-20 right-4 md:right-6 z-50 p-4 rounded-xl shadow-2xl max-w-sm ${
              notification.type === 'error' ? 'bg-red-50 border border-red-200 text-red-800' :
              notification.type === 'warning' ? 'bg-yellow-50 border border-yellow-200 text-yellow-800' :
              notification.type === 'crisis' ? 'bg-red-100 border border-red-300 text-red-900' :
              'bg-blue-50 border border-blue-200 text-blue-800'
            }`}
          >
            <div className="flex items-start justify-between">
              <div>
                <h4 className="font-semibold">{notification.title}</h4>
                <p className="text-sm mt-1">{notification.message}</p>
              </div>
              {notification.type !== 'crisis' && (
                <button
                  onClick={() => removeNotification(notification.id)}
                  className="ml-2 text-xs hover:bg-black/10 rounded px-1"
                >
                  ×
                </button>
              )}
            </div>
          </motion.div>
        ))}
      </AnimatePresence>

      <div className="z-20 relative flex flex-col h-full">
        {/* Chat content area */}
        <div className={`flex-1 overflow-y-auto w-full transition-all duration-300 ${
          therapyState.isTherapyMode ? 'pt-20' : 'pt-6'
        }`}>
          <div className="py-6 md:py-12">
            <PaddingMarging>
              {chatHistory.length >= 1 ? (
                <EnhancedChatInterface
                  chatHistory={chatHistory}
                  loading={loading}
                  alert={alert}
                  reference={bottomRef}
                  therapyMode={therapyState.isTherapyMode}
                  crisisLevel={therapyState.crisisLevel}
                />
              ) : (
                <motion.div
                  initial={{ opacity: 0, scale: 0.9 }}
                  animate={{ opacity: 1, scale: 1 }}
                  className="w-[90%] md:w-[70%] lg:w-[40%] mx-auto mt-[10%] lg:mt-[5%]"
                >
                  <ChatWelcome />
                </motion.div>
              )}
            </PaddingMarging>
          </div>
        </div>

        {/* Enhanced Chat input */}
        <motion.div
          initial={{ y: 100, opacity: 0 }}
          animate={{ y: 0, opacity: 1 }}
          className="glass border-t border-white/25 my-3 md:mb-6 w-full md:w-[85%] lg:w-[70%] px-3 mx-auto pb-4 backdrop-blur-md bg-gradient-to-r from-white/80 to-blue-50/80"
        >
          <ChatInput handleSend={handleSend} setInput={setInput} input={input} loading={loading} />
        </motion.div>
      </div>

      {/* Enhanced Footer */}
      <motion.div
        animate={{ opacity: [0.5, 1, 0.5] }}
        transition={{ duration: 3, repeat: Infinity }}
        className="absolute bottom-3 md:bottom-4 text-xs md:text-sm text-center w-full font-semibold text-slate-500 z-10"
      >
        <div className="flex items-center justify-center space-x-2">
          <span className="w-2 h-2 bg-primary rounded-full animate-pulse-gentle"></span>
          <span>empathy-bot • therapy-enhanced</span>
          <span className="w-2 h-2 bg-primary rounded-full animate-pulse-gentle"></span>
        </div>
      </motion.div>

      {/* Therapy Dashboard Modal */}
      <TherapyDashboard
        isOpen={showTherapyDashboard}
        onClose={() => setShowTherapyDashboard(false)}
      />

      {/* Crisis Safety Panel */}
      <CrisisSafetyPanel
        isVisible={uiState.showCrisisPanel}
        onClose={uiActions.toggleCrisisPanel}
        crisisData={{
          level: therapyState.crisisLevel,
          safetyPlan: therapyState.safetyPlan
        }}
      />
    </div>
  );
};

export default Home;
