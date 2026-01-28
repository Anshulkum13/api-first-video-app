import React, { useEffect, useState, useContext } from 'react';
import { View, Text, FlatList, Image, TouchableOpacity, StyleSheet, ActivityIndicator } from 'react-native';
import apiClient from '../api';
import { AuthContext } from '../context/AuthContext';

const DashboardScreen = ({ navigation }) => {
  const [videos, setVideos] = useState([]);
  const [loading, setLoading] = useState(true);
  const { logout } = useContext(AuthContext);

  useEffect(() => {
    fetchVideos();
  }, []);

  const fetchVideos = async () => {
    try {
      // API-First: Data is fetched entirely from the backend
      const response = await apiClient.get('/video/dashboard');
      setVideos(response.data);
    } catch (error) {
      console.error("Error fetching dashboard content:", error);
    } finally {
      setLoading(false);
    }
  };

  const renderVideoTile = ({ item }) => (
    <TouchableOpacity 
      style={styles.tile} 
      onPress={() => navigation.navigate('VideoPlayer', { videoId: item._id })}
    >
      <Image source={{ uri: item.thumbnail_url }} style={styles.thumbnail} />
      <View style={styles.info}>
        <Text style={styles.title}>{item.title}</Text>
        <Text style={styles.description} numberOfLines={2}>{item.description}</Text>
      </View>
    </TouchableOpacity>
  );

  if (loading) return (
    <View style={styles.centered}><ActivityIndicator size="large" color="#000" /></View>
  );

  return (
    <View style={styles.container}>
      <View style={styles.header}>
        <Text style={styles.headerTitle}>Recommended</Text>
        <TouchableOpacity onPress={logout}><Text style={styles.logoutBtn}>Logout</Text></TouchableOpacity>
      </View>
      <FlatList
        data={videos}
        keyExtractor={(item) => item._id}
        renderItem={renderVideoTile}
        contentContainerStyle={{ paddingBottom: 20 }}
      />
    </View>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#f8f8f8' },
  centered: { flex: 1, justifyContent: 'center', alignItems: 'center' },
  header: { flexDirection: 'row', justifyContent: 'space-between', padding: 20, paddingTop: 50, backgroundColor: '#fff' },
  headerTitle: { fontSize: 22, fontWeight: 'bold' },
  logoutBtn: { color: 'red', fontWeight: 'bold' },
  tile: { backgroundColor: '#fff', marginBottom: 15, elevation: 2 },
  thumbnail: { width: '100%', height: 210 },
  info: { padding: 15 },
  title: { fontSize: 18, fontWeight: 'bold', marginBottom: 5 },
  description: { color: '#666', fontSize: 14 },
});

export default DashboardScreen;