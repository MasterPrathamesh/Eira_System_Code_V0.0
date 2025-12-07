import React, { useEffect, useState } from 'react';
import { motion } from 'framer-motion';
import { Heart, Brain, Shield, Sparkles } from 'lucide-react';
import BlurIn from '../animation/BlurIn';
import TextFade from '../animation/TextFade';
import { useAppContext } from '../../context/MainContext';

const ChatWelcome = () => {
  const { therapyState } = useAppContext();
  
  const therapyHeadings = [
    "Welcome to your safe space. I'm here to listen and support you through whatever you're experiencing.",
    "This is a judgment-free zone where you can explore your thoughts and feelings openly.",
    "I'm trained in various therapeutic approaches to help you find what works best for your healing journey.",
    "Whether you need crisis support, coping strategies, or just someone to listen - I'm here for you.",
    "Your mental health matters. Let's work together to build the tools you need to thrive.",
    "This space is designed for your well-being. Share whatever feels right for you today."
  ];
  
  const casualHeadings = [
    "Hey, good to see you here. What's on your mind today?",
    'Welcome back 🤍 Wanna chat or just chill for a bit?',
    'Yo! Ready when you are.',
    'Hey you, glad you dropped by. Type away whenever you feel like.',
    "Hey there 👋 This space's all yours, take it wherever you want.",
    "Guess who's been waiting to hear from you? (Yep, me 😌)",
    "Let it out, I'm all ears today.",
    "Long day? I'm here for you.",
    'You made it — wanna talk about anything or nothing at all?',
    "Hey sunshine ☀️ What's been up lately?",
    'Just us here. No rush, no pressure.',
    "Feeling things? Same. Let's talk it out.",
    'This chatbox? Judgment-free zone 🫶',
    "Drop a thought, a word, even a sigh — I'm listening.",
  ];
  
  const headings = therapyState.isTherapyMode ? therapyHeadings : casualHeadings;

  const [heading, setHeading] = useState('');

  useEffect(() => {
    const randomIndex = Math.floor(Math.random() * headings.length);
    setHeading(headings[randomIndex]);
  }, []);

  return (
    <motion.div
      initial={{ opacity: 0, scale: 0.9 }}
      animate={{ opacity: 1, scale: 1 }}
      transition={{ duration: 0.8, ease: 'easeOut' }}
      className="text-center space-y-8"
    >
      {/* Main Heading */}
      <div className="text-xl md:text-2xl lg:text-3xl font-semibold text-slate-800 max-w-4xl mx-auto leading-relaxed">
        <BlurIn duration={0.5}>{heading}</BlurIn>
      </div>

      {/* Therapy Mode Indicator */}
      {therapyState.isTherapyMode && (
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.5 }}
          className="flex items-center justify-center space-x-3 p-4 bg-gradient-to-r from-primary/10 to-purple-100 rounded-2xl max-w-md mx-auto"
        >
          <Brain className="w-6 h-6 text-primary" />
          <span className="text-sm font-medium text-slate-700">
            Enhanced Therapy Mode Active
          </span>
          <div className="therapy-indicator w-2 h-2 bg-primary rounded-full"></div>
        </motion.div>
      )}

      {/* Feature Cards */}
      <motion.div
        initial={{ opacity: 0, y: 30 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 0.7, staggerChildren: 0.1 }}
        className="grid grid-cols-1 md:grid-cols-3 gap-4 max-w-3xl mx-auto mt-12"
      >
        <motion.div
          whileHover={{ scale: 1.05 }}
          className="p-6 bg-gradient-to-br from-white/80 to-pink-50/60 backdrop-blur-sm rounded-2xl shadow-xl border border-pink-200/50 hover:shadow-2xl text-center"
        >
          <Heart className="w-8 h-8 text-pink-600 mx-auto mb-3" />
          <h3 className="text-sm font-semibold text-slate-800 mb-2">Emotional Support</h3>
          <p className="text-xs text-slate-600">Compassionate listening and evidence-based guidance</p>
        </motion.div>

        <motion.div
          whileHover={{ scale: 1.05 }}
          className="p-6 bg-gradient-to-br from-white/80 to-pink-50/60 backdrop-blur-sm rounded-2xl shadow-xl border border-pink-200/50 hover:shadow-2xl text-center"
        >
          <Shield className="w-8 h-8 text-green-600 mx-auto mb-3" />
          <h3 className="text-sm font-semibold text-slate-800 mb-2">Safe Space</h3>
          <p className="text-xs text-slate-600">Confidential, judgment-free environment for healing</p>
        </motion.div>

        <motion.div
          whileHover={{ scale: 1.05 }}
          className="p-6 bg-gradient-to-br from-white/80 to-pink-50/60 backdrop-blur-sm rounded-2xl shadow-xl border border-pink-200/50 hover:shadow-2xl text-center"
        >
          <Sparkles className="w-8 h-8 text-primary mx-auto mb-3" />
          <h3 className="text-sm font-semibold text-slate-800 mb-2">Growth Tools</h3>
          <p className="text-xs text-slate-600">Personalized coping strategies and skill building</p>
        </motion.div>
      </motion.div>

      {/* Quick Actions */}
      <motion.div
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ delay: 1 }}
        className="flex flex-wrap justify-center gap-3 mt-8"
      >
        {[
          "I'm feeling anxious",
          "Need someone to talk to",
          "Looking for coping strategies",
          "Just want to check in"
        ].map((suggestion, index) => (
          <motion.button
            key={index}
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
            className="px-4 py-2 text-sm bg-slate-100 hover:bg-slate-200 text-slate-700 rounded-full transition-colors"
          >
            {suggestion}
          </motion.button>
        ))}
      </motion.div>

      {/* Subtle Footer */}
      <motion.div
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ delay: 1.2 }}
        className="text-xs text-slate-500 mt-8"
      >
        <p>Available 24/7 • Crisis support resources included • Your privacy is protected</p>
      </motion.div>
    </motion.div>
  );
};

export default ChatWelcome;
