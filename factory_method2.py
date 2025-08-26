from abc import ABC, abstractmethod

class Report(ABC):
    @abstractmethod
    def generate(self, data) -> str:
        pass

class PDFReport(Report):
    def generate(self, data) -> str:
        return f"Generando reporte PDF con los datos: {data}"

class ExcelReport(Report):
    def generate(self, data) -> str:
        return f"Generando reporte Excel con los datos: {data}"

class ReportFactory:
    @staticmethod
    def create_report(format):
        if format == "PDF":
            return PDFReport()
        elif format == "Excel":
            return ExcelReport()
        else:
            raise ValueError("Tipo de reporte desconocido")

pdf_report = ReportFactory.create_report("PDF")
print(pdf_report.generate({"ventas": [100, 200, 300]}))

excel_report = ReportFactory.create_report("Excel")
print(excel_report.generate({"ventas": [100, 200, 300]}))
