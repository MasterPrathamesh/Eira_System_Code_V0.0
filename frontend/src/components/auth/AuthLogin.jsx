import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { BarLoader } from 'react-spinners';
import useAuthAPI from '../../libs/api_auth';
import { motion } from 'framer-motion';

const AuthLogin = () => {
  const [email, setEmail] = useState('');
  const [pass, setPass] = useState('');
  const [loading, setLoading] = useState(false);
  const [alert, setAlert] = useState(null);
  const { login } = useAuthAPI();
  const navigate = useNavigate();

  const handleSubmit = async e => {
    e.preventDefault();
    setLoading(true);
    setAlert(null);

    const res = await login(email, pass);
    if (res.success) {
      navigate('/chat');
    } else {
      setAlert(res.error);
    }
    setLoading(false);
  };

  return (
    <form
      onSubmit={handleSubmit}
      className="flex flex-col gap-4 w-full font-manrope text-sm md:text-base"
    >
      <div className="relative">
        <input
          type="email"
          placeholder="Your email"
          required
          value={email}
          onChange={e => setEmail(e.target.value)}
          autoComplete="email"
          className="bg-white/80 border-2 border-slate-200 focus:border-primary focus:ring-4 focus:ring-primary/10 px-5 py-3.5 rounded-2xl w-full transition-all duration-200 outline-none text-slate-700 placeholder:text-slate-400"
        />
      </div>
      <div className="relative">
        <input
          type="password"
          placeholder="Your password"
          required
          value={pass}
          onChange={e => setPass(e.target.value)}
          autoComplete="current-password"
          className="bg-white/80 border-2 border-slate-200 focus:border-primary focus:ring-4 focus:ring-primary/10 px-5 py-3.5 rounded-2xl w-full transition-all duration-200 outline-none text-slate-700 placeholder:text-slate-400"
        />
      </div>
      <Link to="/forgot-password" className="text-end text-indigo-600 hover:text-indigo-700 font-medium text-sm transition-colors duration-200">
        Forgot Password?
      </Link>
      <button
        type="submit"
        disabled={loading}
        className={`mt-2 cursor-pointer disabled:cursor-progress disabled:opacity-70 text-white font-semibold hover:opacity-90 transition-opacity duration-200 ${alert ? 'bg-red-600' : 'bg-indigo-600'} px-5 py-3.5 rounded-xl w-full`}
      >
        {loading ? (
          <BarLoader className="my-2 mx-auto" color="white" />
        ) : alert ? (
          <div className="text-white w-full truncate">{alert}</div>
        ) : (
          'Continue'
        )}
      </button>
      <Link to="/signup" className="text-indigo-600 hover:text-indigo-700 font-medium text-center mt-2 transition-colors duration-200">
        New here? <span className="underline">Create an account</span>
      </Link>
    </form>
  );
};

export default AuthLogin;
