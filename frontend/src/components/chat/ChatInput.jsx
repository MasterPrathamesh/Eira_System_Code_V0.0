import React from 'react';
import { motion } from 'framer-motion';
import { ArrowRight, Mic, Paperclip } from 'lucide-react';

const ChatInput = ({ handleSend, input, setInput, loading }) => {
  const toDisable = () => {
    if (loading || input.length < 1) {
      return true;
    }
    return false;
  };

  const handleKeyDown = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSend(e);
    }
  };

  return (
    <motion.form
      initial={{ y: 20, opacity: 0 }}
      animate={{ y: 0, opacity: 1 }}
      className="flex w-full items-end gap-3 p-4 bg-white/80 backdrop-blur-md rounded-3xl shadow-2xl border border-white/50"
      onSubmit={handleSend}
    >
      {/* Voice Input Button */}
      <motion.button
        whileHover={{ scale: 1.05 }}
        whileTap={{ scale: 0.95 }}
        type="button"
        className="p-3 text-slate-600 hover:text-blue-600 hover:bg-gradient-to-r hover:from-blue-50 hover:to-purple-50 rounded-full transition-all duration-300 hover:shadow-lg"
      >
        <Mic className="w-5 h-5" />
      </motion.button>

      {/* Text Input Area */}
      <div className="flex-1 relative">
        <textarea
          rows={1}
          placeholder="Share what's on your mind..."
          value={input}
          onChange={e => setInput(e.target.value)}
          onKeyDown={handleKeyDown}
          onInput={e => {
            e.target.style.height = 'auto';
            e.target.style.height = Math.min(e.target.scrollHeight, 120) + 'px';
          }}
          className="w-full bg-transparent text-slate-700 placeholder-slate-500 resize-none overflow-y-auto leading-relaxed max-h-30 focus:outline-none text-sm md:text-base"
          disabled={loading}
        />
        
        {/* Character Count */}
        {input.length > 100 && (
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            className="absolute bottom-0 right-0 text-xs text-slate-400"
          >
            {input.length}/500
          </motion.div>
        )}
      </div>

      {/* Attachment Button */}
      <motion.button
        whileHover={{ scale: 1.05 }}
        whileTap={{ scale: 0.95 }}
        type="button"
        className="p-3 text-slate-600 hover:text-blue-600 hover:bg-gradient-to-r hover:from-blue-50 hover:to-purple-50 rounded-full transition-all duration-300 hover:shadow-lg"
      >
        <Paperclip className="w-5 h-5" />
      </motion.button>

      {/* Send Button */}
      <motion.button
        whileHover={{ scale: toDisable() ? 1 : 1.05 }}
        whileTap={{ scale: toDisable() ? 1 : 0.95 }}
        type="submit"
        disabled={toDisable()}
        className={`p-3 rounded-full shadow-xl transition-all duration-300 ${
          toDisable()
            ? 'bg-slate-300 text-slate-500 cursor-not-allowed'
            : 'bg-gradient-to-r from-primary to-primary-dark text-white shadow-lg hover:shadow-xl'
        }`}
      >
        {loading ? (
          <motion.div
            animate={{ rotate: 360 }}
            transition={{ duration: 1, repeat: Infinity, ease: 'linear' }}
            className="w-5 h-5 border-2 border-white border-t-transparent rounded-full"
          />
        ) : (
          <ArrowRight className="w-5 h-5" />
        )}
      </motion.button>
    </motion.form>
  );
};

export default ChatInput;
