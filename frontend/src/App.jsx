import { Navigate, Route, Routes } from 'react-router-dom'
import { RotaPrivada, RotaPublica } from './components/Rotas.jsx'
import Finalizacao from './pages/Finalizacao.jsx'
import Home from './pages/Home.jsx'
import Login from './pages/Login.jsx'
import Questionario from './pages/Questionario.jsx'
import RecuperarSenha from './pages/RecuperarSenha.jsx'
import RedefinirSenha from './pages/RedefinirSenha.jsx'
import Register from './pages/Register.jsx'

function App() {
  return (
    <Routes>
      <Route path="/" element={<Navigate to="/inicio" replace />} />
      <Route path="/login" element={<RotaPublica><Login /></RotaPublica>} />
      <Route path="/cadastro" element={<RotaPublica><Register /></RotaPublica>} />
      <Route path="/recuperar-senha" element={<RotaPublica><RecuperarSenha /></RotaPublica>} />
      {/* Sem RotaPublica: o link do e-mail precisa abrir mesmo com alguém logado neste navegador */}
      <Route path="/redefinir-senha" element={<RedefinirSenha />} />
      <Route path="/inicio" element={<RotaPrivada><Home /></RotaPrivada>} />
      <Route path="/questionario" element={<RotaPrivada><Questionario /></RotaPrivada>} />
      <Route path="/concluido" element={<RotaPrivada><Finalizacao /></RotaPrivada>} />
      <Route path="*" element={<Navigate to="/inicio" replace />} />
    </Routes>
  )
}

export default App
