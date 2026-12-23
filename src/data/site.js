export const site = {
  name: 'Abhishek Bade',
  title: 'Advocate Abhishek Bade',
  phone: '+919518707103',
  phoneShown: '95187 07103',
  whatsapp: '919518707103',
  street: 'Office 202, Second Floor, Ekbote Hospital, Kushabhau Jejurikar Road, Revenue Colony',
  city: 'Pune',
  state: 'Maharashtra',
  pin: '411005',
  google: 'https://share.google/YTr8EaA5od2XW3H2j',
  instagram: 'https://www.instagram.com/advabhishekbade',
  linkedin: 'https://www.linkedin.com/in/abhishek-bade-a62238106',
  // Fill these in and they appear on the About page. Leave empty to hide.
  enrolment: '',
  qualifications: '',
  barAssociation: '',
  hours: '',
  // Date the legal information was last checked.
  reviewed: '2026-12-23',
};
export const address = `${site.street}, ${site.city}, ${site.state} ${site.pin}`;
export const addressMr = 'ऑफिस २०२, दुसरा मजला, एकबोटे हॉस्पिटल, कुशाभाऊ जेजुरीकर रोड, रेव्हेन्यू कॉलनी, पुणे ४११००५';
export const directions = `https://www.google.com/maps/dir/?api=1&destination=${encodeURIComponent('Ekbote Hospital, Kushabhau Jejurikar Road, Revenue Colony, Pune 411005')}`;
export const wa = (text) => `https://wa.me/${site.whatsapp}?text=${encodeURIComponent(text)}`;
export const waHello = wa('Hello Advocate Bade, I would like to discuss a legal matter.');
