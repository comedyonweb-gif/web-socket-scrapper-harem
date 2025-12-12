"""
Veriyi farklı formatlarda kaydetme modülü
"""
import pandas as pd
import json
from datetime import datetime
import os
from utils import ensure_dir, logger
from config import OUTPUT_DIR


class DataExporter:
    """Veri dışa aktarma sınıfı"""
    
    def __init__(self, output_dir=OUTPUT_DIR):
        self.output_dir = output_dir
        ensure_dir(output_dir)
    
    def export_to_csv(self, data, filename=None):
        """CSV formatında kaydet"""
        if filename is None:
            filename = f"altin_fiyat_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        
        filepath = os.path.join(self.output_dir, filename)
        
        if isinstance(data, list):
            df = pd.DataFrame(data)
        elif isinstance(data, pd.DataFrame):
            df = data
        else:
            raise ValueError("Veri list veya DataFrame olmalıdır")
        
        df.to_csv(filepath, index=False, encoding='utf-8-sig')
        logger.info(f"Veri CSV olarak kaydedildi: {filepath}")
        return filepath
    
    def export_to_excel(self, data, filename=None):
        """Excel formatında kaydet"""
        if filename is None:
            filename = f"altin_fiyat_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
        
        filepath = os.path.join(self.output_dir, filename)
        
        if isinstance(data, list):
            df = pd.DataFrame(data)
        elif isinstance(data, pd.DataFrame):
            df = data
        else:
            raise ValueError("Veri list veya DataFrame olmalıdır")
        
        with pd.ExcelWriter(filepath, engine='xlsxwriter') as writer:
            df.to_excel(writer, sheet_name='Altın Fiyatları', index=False)
            
            # Formatlamalar
            workbook = writer.book
            worksheet = writer.sheets['Altın Fiyatları']
            
            # Sütun genişliklerini ayarla
            for idx, col in enumerate(df.columns):
                max_len = max(df[col].astype(str).map(len).max(), len(str(col))) + 2
                worksheet.set_column(idx, idx, max_len)
        
        logger.info(f"Veri Excel olarak kaydedildi: {filepath}")
        return filepath
    
    def export_to_json(self, data, filename=None):
        """JSON formatında kaydet"""
        if filename is None:
            filename = f"altin_fiyat_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        filepath = os.path.join(self.output_dir, filename)
        
        if isinstance(data, pd.DataFrame):
            data = data.to_dict(orient='records')
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        
        logger.info(f"Veri JSON olarak kaydedildi: {filepath}")
        return filepath
    
    def export(self, data, format_type='xlsx', filename=None):
        """Belirtilen formatta veriyi kaydet"""
        format_type = format_type.lower()
        
        if format_type == 'csv':
            return self.export_to_csv(data, filename)
        elif format_type in ['xlsx', 'excel']:
            return self.export_to_excel(data, filename)
        elif format_type == 'json':
            return self.export_to_json(data, filename)
        else:
            raise ValueError(f"Desteklenmeyen format: {format_type}")
