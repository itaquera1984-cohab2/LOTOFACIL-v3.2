"""
Módulo de Predição Quântica para Análise de Loteria
Lê dados do banco SQLite e lista temporária para realizar predições
"""

import sqlite3
import pandas as pd
import numpy as np
from pathlib import Path
from typing import List, Dict, Tuple
from datetime import datetime

class QuantumPredictor:
    """Predidor Quântico que integra dados de banco SQLite e lista temporária"""
    
    def __init__(self, db_path: str = None):
        """
        Inicializa o preditor quântico
        
        Args:
            db_path: Caminho para o banco de dados SQLite
        """
        self.db_path = db_path or "backend/data/lottery.db"
        self.temporary_list = []
        self.historical_data = None
        
    def load_from_database(self) -> pd.DataFrame:
        """
        Lê dados do banco SQLite
        
        Returns:
            DataFrame com os dados históricos
        """
        try:
            conn = sqlite3.connect(self.db_path)
            query = "SELECT * FROM lottery_results ORDER BY date DESC"
            df = pd.read_sql_query(query, conn)
            conn.close()
            self.historical_data = df
            return df
        except Exception as e:
            print(f"Erro ao ler banco de dados: {e}")
            return pd.DataFrame()
    
    def load_temporary_list(self, numbers: List[int]) -> None:
        """
        Carrega lista temporária de números
        
        Args:
            numbers: Lista de números para análise
        """
        self.temporary_list = list(set(numbers))
        print(f"Lista temporária carregada com {len(self.temporary_list)} números")
    
    def combine_data_sources(self) -> Dict:
        """
        Combina dados do banco SQLite com lista temporária
        
        Returns:
            Dicionário com dados combinados
        """
        combined_data = {
            "database": self.historical_data.to_dict() if self.historical_data is not None else {},
            "temporary_list": self.temporary_list,
            "combined_count": len(self.temporary_list)
        }
        return combined_data
    
    def predict_numbers(self, count: int = 6) -> List[int]:
        """
        Prediz números usando análise quântica
        
        Args:
            count: Quantidade de números a predizer
            
        Returns:
            Lista de números preditos
        """
        if self.historical_data is None or self.historical_data.empty:
            print("Aviso: Nenhum dado histórico carregado. Usando lista temporária.")
            if len(self.temporary_list) >= count:
                return sorted(np.random.choice(self.temporary_list, count, replace=False).tolist())
            else:
                return sorted(self.temporary_list)
        
        # Análise de frequência dos números históricos
        all_numbers = []
        if "numbers" in self.historical_data.columns:
            for row in self.historical_data["numbers"]:
                if isinstance(row, str):
                    all_numbers.extend([int(x) for x in row.split(",")])
        
        # Calcular frequência
        frequency = {}
        for num in all_numbers:
            frequency[num] = frequency.get(num, 0) + 1
        
        # Incorporar números da lista temporária
        for num in self.temporary_list:
            frequency[num] = frequency.get(num, 0) + 0.5  # Peso menor
        
        # Selecionar top numbers
        sorted_numbers = sorted(frequency.items(), key=lambda x: x[1], reverse=True)
        predicted = [num for num, _ in sorted_numbers[:count]]
        
        return sorted(predicted[:count])
    
    def generate_report(self) -> Dict:
        """
        Gera relatório de predição
        
        Returns:
            Dicionário com relatório completo
        """
        predicted_numbers = self.predict_numbers()
        combined_data = self.combine_data_sources()
        
        report = {
            "timestamp": datetime.now().isoformat(),
            "predicted_numbers": predicted_numbers,
            "database_records": len(self.historical_data) if self.historical_data is not None else 0,
            "temporary_list_count": len(self.temporary_list),
            "data_sources": {
                "database": "Carregado" if self.historical_data is not None and not self.historical_data.empty else "Vazio",
                "temporary_list": "Carregado" if self.temporary_list else "Vazio"
            },
            "combined_data": combined_data
        }
        
        return report
