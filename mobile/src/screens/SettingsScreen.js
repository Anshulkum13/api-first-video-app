import React, { useState, useEffect, useContext } from 'react';
import { View, Text, StyleSheet, TouchableOpacity } from 'react-native';
import { AuthContext } from '../context/AuthContext';
import apiClient from '../api';

const SettingsScreen = () => {
  const { logout } = useContext(AuthContext);
  const [profile, setProfile] = useState({ name: '', email: '' });

  useEffect(() => {
    // Fetch profile info from the /auth/me endpoint
    apiClient.get('/auth/me')
      .then(res => setProfile(res.data))
      .catch(err => console.log(err));
  }, []);

  return (
    <View style={styles.container}>
      <View style={styles.card}>
        <Text style={styles.label}>Name</Text>
        <Text style={styles.value}>{profile.name || 'Loading...'}</Text>
        
        <Text style={styles.label}>Email</Text>
        <Text style={styles.value}>{profile.email || 'Loading...'}</Text>
      </View>

      <TouchableOpacity style={styles.logoutBtn} onPress={logout}>
        <Text style={styles.logoutText}>Logout</Text>
      </TouchableOpacity>
    </View>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, padding: 20, backgroundColor: '#f5f5f5' },
  card: { backgroundColor: '#fff', padding: 20, borderRadius: 10, marginBottom: 20 },
  label: { color: '#888', fontSize: 12, textTransform: 'uppercase', marginBottom: 5 },
  value: { fontSize: 18, fontWeight: 'bold', marginBottom: 15 },
  logoutBtn: { backgroundColor: '#ff3b30', padding: 15, borderRadius: 8, alignItems: 'center' },
  logoutText: { color: '#fff', fontWeight: 'bold' }
});

export default SettingsScreen;