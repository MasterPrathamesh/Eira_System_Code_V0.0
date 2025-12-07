import React from 'react';
import { Link } from 'react-router-dom';
import AuthLogin from '../../components/auth/AuthLogin';

const Login = () => {
  return (
    <div className="flex flex-col justify-center items-center bg-gradient-to-br from-blue-50 via-purple-50 to-pink-50 w-full min-h-[100svh] h-full px-4 lg:px-20 font-manrope">
      <div className="text-slate-800 font-bold text-3xl md:text-4xl lg:text-5xl text-center mb-8">
        Welcome Back <br className="block md:hidden" />
        <span className="text-indigo-600">Mate</span> 👋🏻
      </div>

      <div className="w-full md:w-[70%] lg:w-[30%] my-6">
        <div className="bg-white/90 backdrop-blur-sm p-8 md:p-10 rounded-3xl shadow-lg border border-white/50">
          <div className="text-center text-slate-700 font-semibold text-lg mb-6">Enter your Credentials</div>
          <AuthLogin />
        </div>
      </div>

      <div className="text-center w-[95%] md:w-[80%] lg:w-[60%] pt-12 text-slate-600 text-xs md:text-sm">
        <div className="bg-white/70 backdrop-blur-sm p-6 rounded-2xl">
          <p className="leading-relaxed">
            I'm all ears! Your feedback means the world to me, help me make this better!
          </p>
          <a
            href="mailto:paleryapratham@gmail.com?subject=Empathybot feedback"
            className="text-indigo-600 hover:text-indigo-700 font-semibold inline-block mt-3 hover:underline"
          >
            Feedback Please →
          </a>
        </div>
      </div>

      <div className="fixed bottom-6 font-semibold text-slate-400 text-xs">empathy-bot</div>
    </div>
  );
};

export default Login;
