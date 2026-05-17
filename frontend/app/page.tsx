'use client';

import { useState, useRef, useEffect } from 'react';

interface Message {
  id: string;
  role: 'user' | 'assistant';
  content: string;
  timestamp: Date;
}

export default function Home() {
  const [messages, setMessages] = useState<Message[]>([]);
   const [input, setInput] = useState('');
   const [loading, setLoading] = useState(false);
   const [error, setError] = useState('');
   const messagesEndRef = useRef<HTMLDivElement>(null);
 
   // Auto-scroll to bottom when new messages arrive
   const scrollToBottom = () => {
     messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
   };
 
   useEffect(() => {
     scrollToBottom();
   }, [messages]);
 
   const sendMessage = async (e: React.FormEvent) => {
     e.preventDefault();
     
     if (!input.trim()) return;
 
     // Add user message to chat
     const userMessage: Message = {
       id: Date.now().toString(),
       role: 'user',
       content: input,
       timestamp: new Date(),
     };
 
     setMessages((prev) => [...prev, userMessage]);
     setInput('');
     setLoading(true);
     setError('');
 
     try {
       // Send to FastAPI backend
       const response = await fetch('http://localhost:8000/chat', {
         method: 'POST',
         headers: {
           'Content-Type': 'application/json',
         },
         body: JSON.stringify({ message: input }),
       });
 
       if (!response.ok) {
         throw new Error(`API error: ${response.statusText}`);
       }
 
       const data = await response.json();
 
       // Add AI response to chat
       const assistantMessage: Message = {
         id: (Date.now() + 1).toString(),
         role: 'assistant',
         content: data.response,
         timestamp: new Date(),
       };
 
       setMessages((prev) => [...prev, assistantMessage]);
     } catch (err) {
       const errorMsg = err instanceof Error ? err.message : 'Connection failed. Is the backend running?';
       setError(errorMsg);
       console.error('Chat error:', err);
     } finally {
       setLoading(false);
     }
   };
 
   return (
     <div className="flex flex-col h-screen bg-gray-900 text-white">
       {/* Header */}
       <div className="bg-gray-800 border-b border-gray-700 p-4">
         <h1 className="text-2xl font-bold">💬 Gwen 3 Chatbot</h1>
         <p className="text-gray-400 text-sm">Running locally on your PC</p>
       </div>
 
       {/* Messages Container */}
       <div className="flex-1 overflow-y-auto p-4 space-y-4">
         {messages.length === 0 ? (
           <div className="flex items-center justify-center h-full text-gray-400">
             <div className="text-center">
               <p className="text-lg mb-2">👋 Say hello to start chatting!</p>
               <p className="text-sm">Your conversation with Gwen 3 0.6B</p>
             </div>
           </div>
         ) : (
           messages.map((msg) => (
             <div
               key={msg.id}
               className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}
             >
               <div
                 className={`max-w-xs lg:max-w-md xl:max-w-lg px-4 py-2 rounded-lg ${
                   msg.role === 'user'
                     ? 'bg-blue-600 text-white'
                     : 'bg-gray-700 text-gray-100'
                 }`}
               >
                 <p className="text-sm">{msg.content}</p>
                 <p className="text-xs opacity-50 mt-1">
                   {msg.timestamp.toLocaleTimeString()}
                 </p>
               </div>
             </div>
           ))
         )}
 
         {loading && (
           <div className="flex justify-start">
             <div className="bg-gray-700 px-4 py-2 rounded-lg">
               <div className="flex space-x-2">
                 <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce"></div>
                 <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce delay-100"></div>
                 <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce delay-200"></div>
               </div>
             </div>
           </div>
         )}
 
         {error && (
           <div className="bg-red-900 text-red-100 p-3 rounded text-sm">
             ❌ Error: {error}
           </div>
         )}
 
         <div ref={messagesEndRef} />
       </div>
 
       {/* Input Form */}
       <div className="bg-gray-800 border-t border-gray-700 p-4">
         <form onSubmit={sendMessage} className="flex gap-2">
           <input
             type="text"
             value={input}
             onChange={(e) => setInput(e.target.value)}
             placeholder="Type your message..."
             disabled={loading}
             className="flex-1 bg-gray-700 text-white px-4 py-2 rounded border border-gray-600 focus:outline-none focus:border-blue-500 disabled:opacity-50"
           />
           <button
             type="submit"
             disabled={loading || !input.trim()}
             className="bg-blue-600 hover:bg-blue-700 disabled:opacity-50 px-6 py-2 rounded font-semibold transition"
           >
             {loading ? '⏳' : '📤'} Send
           </button>
         </form>
       </div>
     </div>
   );
 }
 