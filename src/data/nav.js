import { matters } from './matters.js';
export const tools = [
  { href: '/#case-file', name: 'Case file', mr: 'केस फाइल', text: 'Answer three questions. Get the papers to bring and a message ready for WhatsApp.' },
  { href: '/ipc-to-bns/', name: 'IPC to BNS finder', mr: 'IPC ते BNS', text: 'Look up the new number of an old IPC or CrPC section.' },
  { href: '/cheque-bounce-calculator/', name: 'Cheque bounce dates', mr: 'चेक बाऊन्स तारखा', text: 'Work out the last days for the notice, the payment and the complaint.' },
];
export const practice = matters.map((m) => ({ href: `/practice/${m.slug}/`, name: m.short, mr: m.mr }));
